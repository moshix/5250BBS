#!/usr/bin/env python3
"""Checks on the generated OS/400 source that the generator itself does not make.

    cd generator
    python3 test_generator.py

The source is generated into a temporary folder, so src/ is not touched.
"""
import os, re, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = tempfile.mkdtemp(prefix='ovtest') + '/'
r = subprocess.run([sys.executable, 'build.py'], cwd=HERE, env=dict(os.environ, OV_OUT=OUT), capture_output=True, text=True)
BUILD_ERR = r.stderr
SRC = {n: open(OUT + n).read().splitlines() for n in os.listdir(OUT)} if r.returncode == 0 else {}
ns = {}
if r.returncode == 0:
    # the generator's lists of data files, screens and programs
    os.chdir(HERE)
    for f in re.search(r"ORDER = (\[.*\])", open('build.py').read()).group(1).strip('[]').replace("'", '').split(', '):
        exec(compile(open(f).read(), f, 'exec'), ns)
def rpg(name): return [l.ljust(80) for l in SRC[name + '.RPGLE']]
def text(name):
    # the calculations as one string, with long literals that the generator
    # split over several lines ('abc' + 'def') joined back together
    return re.sub(r"'\s*\+\s*'", '', ' '.join(l[35:].strip() for l in rpg(name) if l[5] == 'C'))
def sr(name, tag):
    # the lines of one subroutine
    L = rpg(name); i = next(k for k, l in enumerate(L) if l[5] == 'C' and l[11:25].strip() == tag and l[25:35].strip() == 'BEGSR')
    j = next(k for k in range(i, len(L)) if L[k][25:35].strip() == 'ENDSR')
    return '\n'.join(L[i:j + 1])
def dspecs(name):
    """name -> (length, decimals) for the stand-alone fields of a program."""
    d = {}
    for l in rpg(name):
        if len(l) > 6 and l[5] == 'D' and l[6:21].strip() and l[23:25] == 'S ':
            d[l[6:21].strip()] = (l[32:39].strip(), l[39], l[40:42].strip())
    return d
def calls(name):
    """[(program called, [parm names])] for every CALL of a literal name."""
    out, cur = [], None
    for l in rpg(name):
        if len(l) < 36 or l[5] != 'C': continue
        op = l[25:35].strip()
        if op == 'CALL':
            m = re.match(r"'(\w+)'", l[35:49].strip()); cur = [m.group(1), []] if m else None
            if cur: out.append(cur)
        elif op == 'PARM' and cur: cur[1].append(l[49:63].strip())
        else: cur = None
    return out
def entry(name):
    parms, on = [], False
    for l in rpg(name):
        if len(l) < 36 or l[5] != 'C': continue
        op = l[25:35].strip()
        if op == 'PLIST': on = l[11:25].strip() == '*ENTRY'; continue
        if on and op == 'PARM': parms.append(l[49:63].strip())
        elif on: on = False
    return parms
class Generated(unittest.TestCase):
    def test_builds(self):
        self.assertEqual(r.returncode, 0, BUILD_ERR)
    def test_screens_end_by_column_79(self):
        # every field and constant on every screen, its attribute byte included
        for n, L in SRC.items():
            if not n.endswith('.DDS') or n[:-4] not in ns['DSP']: continue
            for l in L:
                if len(l) < 44 or l[6] == '*' or l[16] in 'RHK': continue
                pos = l[41:44].strip()
                if not pos: continue
                if l[18:28].strip():
                    ln = int(l[29:34])
                else:
                    m = re.search(r"'(.*?)'?$", l[44:]); ln = len(m.group(1)) if m else 0
                    if ln == 0: continue
                    if l[44:].rstrip().endswith('-'):
                        continue  # long constants are checked by the generator
                self.assertLessEqual(int(pos) + ln - 1, 79, (n, l))
    def test_no_calendar_or_animation_left(self):
        gone = ['OVCAL', 'OVCALP', 'CALREC', 'OVREMD', 'OVPREFP', 'PREFREC', 'MINCAL', 'ARTSEL', 'MASCOT', 'MNAMES',
                'OVROOM', 'OVCAUT', 'OVHOLI', 'OVCSRC', 'OVMEET',
                # documents and spreadsheets were removed too
                'OVDOC', 'OVDOCP', 'OVDOCLP', 'DOCREC', 'OVSHEET', 'OVSHTP', 'OVSHCP', 'SHTREC']
        for n, L in SRC.items():
            if n == 'BLDOFF.CLLE': continue  # deletes the old objects on purpose
            text = '\n'.join(L).upper()
            for g in gone:
                self.assertIsNone(re.search(r'\b%s\b' % g, text), (n, g))
        menu = '\n'.join(SRC['OFFMNU.DDS'])
        for fld in ['MCT', 'MC1', 'MA1', 'ART']:
            self.assertNotRegex(menu, r'\b%s\b' % fld)
        for gone_file in ['OVCAL.RPGLE', 'OVREMD.RPGLE', 'OVCAL.DDS', 'OVCALP.DDS', 'OVPREFP.DDS', 'OVDOC.RPGLE', 'OVSHEET.RPGLE', 'OVDOCP.DDS']:
            self.assertNotIn(gone_file, SRC)
    def test_every_call_has_matching_parameters(self):
        # a PARM of the wrong length or type corrupts storage at run time
        for p in ns['PG']:
            for tgt, parms in calls(p):
                if tgt in ('OVSYSN', 'QCMDEXC'): continue
                self.assertIn(tgt, ns['PG'], (p, tgt))
                ep = entry(tgt)
                self.assertEqual(len(parms), len(ep), (p, 'calls', tgt))
                mine, theirs = dspecs(p), dspecs(tgt)
                for a, b in zip(parms, ep):
                    if a in mine and b in theirs:
                        self.assertEqual(mine[a], theirs[b], (p, a, tgt, b))
    def test_menu_programs_exist(self):
        menu = '\n'.join(rpg('OFFMENU') + rpg('OVADM'))
        for pgm in re.findall(r"PGMNAM = '(\w+)'", menu) + re.findall(r"SP\(\d\) = '(OV\w+)'", menu):
            self.assertIn(pgm, ns['PG'], pgm)
    def test_build_script_makes_everything(self):
        b = '\n'.join(SRC['BLDOFF.CLLE'])
        for f in ['OVCONFP', 'OVTOPP', 'OVPOSTP', 'OVPSTLP', 'OVVOTEP', 'OVKARMP', 'OVONLP']:
            self.assertIn('CRTPF      FILE(OFFICE/%s)' % f, b)
        for d in ['OVCONF', 'OVTOPC', 'OVPOST', 'OVCHAT']:
            self.assertIn('CRTDSPF    FILE(OFFICE/%s)' % d, b)
            self.assertIn('CRTBNDRPG  PGM(OFFICE/%s)' % d, b)
        self.assertIn('DLTPGM     PGM(OFFICE/OVCAL)', b)
        self.assertIn('DLTPGM     PGM(OFFICE/OVDOC)', b); self.assertIn('DLTPGM     PGM(OFFICE/OVSHEET)', b)
        self.assertNotIn('DLTF       FILE(OFFICE/OVDOCP)', b, 'document data must be kept')
        self.assertNotIn('DLTF       FILE(OFFICE/OVCALP)', b, 'calendar data must be kept')
        # every data file a program opens is created by the build
        for p in ns['PG']:
            for l in rpg(p):
                if len(l) > 40 and l[5] == 'F' and 'DISK' in l:
                    self.assertIn(l[6:16].strip(), ns['PFS'], (p, l))
    def test_board_files_are_unique(self):
        for f in ['OVCONFP', 'OVTOPP', 'OVPOSTP', 'OVPSTLP', 'OVVOTEP', 'OVKARMP', 'OVONLP']:
            self.assertTrue(any(l[44:].strip() == 'UNIQUE' for l in SRC[f + '.DDS']), f)
    def test_roll_keys(self):
        # the chat uses F7/F8 for its history instead (test_chat_keys)
        for f, recs in (('OVPOST', ['PSREAD', 'PSEDIT']),):
            L = SRC[f + '.DDS']
            for rec in recs:
                i = next(k for k, l in enumerate(L) if l[16] == 'R' and l[18:28].strip() == rec)
                body = []
                for l in L[i:]:
                    if l is not L[i] and l[16] == 'R': break
                    body.append(l)
                text = '\n'.join(body)
                self.assertIn('ROLLUP(27)', text, rec); self.assertIn('ROLLDOWN(28)', text, rec)
            self.assertIn('*IN27', '\n'.join(rpg(f))); self.assertIn('*IN28', '\n'.join(rpg(f)))
    def test_topic_needs_its_opening_post(self):
        # the topic is written in WRTOP only after the editor saved, and is
        # deleted again if the opening post could not be written
        self.assertRegex(sr('OVPOST', 'NEWTOP'), r"IF\s+SAVED = '1'\s+C\s+EXSR\s+WRTOP")
        self.assertIn("There is nothing to post yet.", text('OVPOST'))
        wr = sr('OVPOST', 'WRTOP')
        self.assertRegex(wr, r'EXSR\s+WRPOST'); self.assertRegex(wr, r'DELETE\s+TOPREC')
    def test_votes_and_karma(self):
        body = text('OVPOST')
        self.assertIn('You cannot vote on your own post.', body)
        self.assertIn('You cannot give karma to yourself.', body)
        self.assertIn('You already gave a karma point for this post.', body)
    def test_board_always_keeps_an_administrator(self):
        body = text('OVUSRM')
        self.assertIn('You cannot take away your own administrator rights.', body)
        self.assertIn('is the last administrator and must stay one.', body)
        self.assertIn('is the last administrator and must stay.', body)
        self.assertIn('You cannot remove or disable yourself.', body)
        # the count only includes administrators who are active
        self.assertRegex(sr('OVUSRM', 'CNTADM'), r"IF\s+USADM = 'Y' AND USSTAT = 'A'")
        # on remove/disable the count is taken before the CHAIN that locks
        L = [l for l in rpg('OVUSRM') if l[5] == 'C']
        i = next(k for k, l in enumerate(L) if 'is the last administrator and must stay.' in l or
                 ('must stay.' in l and 'stay one' not in l))
        before = '\n'.join(L[max(0, i - 8):i])
        self.assertRegex(before, r'EXSR\s+CNTADM[\s\S]*CHAIN\s+USERREC')
        # the refused change puts Y back on the screen and asks again
        ed = sr('OVUSRM', 'EDITU')
        self.assertRegex(ed, r"EVAL\s+EADM = 'Y'\s+C\s+EVAL\s+EMSG = 'You cannot take away")
    def test_go_bbs_menu(self):
        b = '\n'.join(SRC['BLDOFF.CLLE'])
        # GO OFFICE/BBS opens the board, and the old OFFICE/OFFICE still does
        self.assertIn('CRTMNU     MENU(OFFICE/BBS) TYPE(*PGM) PGM(OFFICE/OFFMNUC)', b)
        self.assertIn('CRTMNU     MENU(OFFICE/OFFICE) TYPE(*PGM) PGM(OFFICE/OFFMNUC)', b)
        self.assertIn('Type GO OFFICE/BBS', b)
        self.assertIn('INLMNU(OFFICE/BBS)', text('OVUSRM'))
        for l in SRC['BLDOFF.CLLE']: self.assertLessEqual(len(l), 80, l)
    def test_chat_uses_every_row(self):
        # rows 2 to 23 all carry something; 19 of them are chat history
        L = SRC['OVCHAT.DDS']; rows, on, hist = set(), False, 0
        for l in L:
            if len(l) > 16 and l[16] == 'R': on = l[18:28].strip() in ('CHATSCR', 'SAYREC'); continue
            if on and len(l) > 43 and l[6] != '*' and l[38:41].strip():
                rows.add(int(l[38:41]))
                if re.match(r'CH\d\d$', l[18:28].strip()): hist += 1
        self.assertEqual(hist, 19)
        self.assertEqual(sorted(rows), list(range(1, 24)))
        body = text('OVCHAT')
        self.assertIn('OFFS = OFFS + 19', body); self.assertIn('OFFS = OFFS - 19', body)
    def test_mail_deletion_is_per_person(self):
        # option 4 deletes only my copy; Messages still deletes outright
        self.assertRegex('\n'.join(rpg('OVMAIL')), r"WHEN\s+OP = '4'\s+C\s+EXSR\s+DELMINE")
        self.assertRegex('\n'.join(rpg('OVMSGS')), r"WHEN\s+OP = '4'\s+C\s+KEY2\s+CHAIN\s+MSGREC")
        d = sr('OVMAIL', 'DELMINE')
        # the memo itself goes only when the other person's mark is found ...
        self.assertRegex(d, r"KDWHO = OTHSDE[\s\S]*CHAIN\(N\)\s+MDELREC\s+C\s+IF\s+%FOUND\(OVMDELP\)\s+C\s+DELETE\s+MAILREC")
        # ... and otherwise only my mark is written
        els = d[d.index('ELSE'):]
        self.assertNotRegex(els, r'DELETE\s+MAILREC')
        self.assertRegex(els, r'DXWHO = MYSIDE[\s\S]*WRITE\s+MDELREC')
        # a deleted memo is hidden from the folder it was deleted from
        self.assertRegex('\n'.join(rpg('OVMAIL')), r"EXSR\s+VISCHK\s+C\s+IF\s+\(\(SENT = '1'")
        v = sr('OVMAIL', 'VISCHK')
        self.assertRegex(v, r"IF\s+SENT = '1'\s+C\s+EVAL\s+KDWHO = 'S'")
        self.assertTrue(any(l[16] == 'R' and l[18:28].strip() == 'MDELREC' for l in SRC['OVMDELP.DDS']))
        self.assertIn('OVMDELP', ns['PFS'])
    def test_mail_clean_up_by_date(self):
        c = sr('OVMAIL', 'CLEAN')
        self.assertRegex(c, r'EXSR\s+PARSED')
        self.assertRegex(c, r'IF\s+N8 < DUEVAL')
        # both folders, each only through the per-person delete
        self.assertRegex(c, r"MMTO = PGMUSR AND YBOX <> 'S'")
        # the generator may wrap the condition onto a continuation line
        self.assertRegex(c, r"GONE = '0' AND MMFROM = PGMUSR AND YBOX <>\s+(C\s+)?'M'")
        self.assertNotRegex(c, r'DELETE\s+MAILREC')
        # the function key line is a named constant in the D specs
        dsp = ''.join(l[44:].strip().rstrip('-') for l in rpg('OVMAIL') if l[5] == 'D')
        self.assertIn('F11=Clean up', dsp.replace("'", ''))
        self.assertRegex('\n'.join(rpg('OVMAIL')), r"IF\s+\*IN11 = \*ON\s+C\s+EXSR\s+CLEAN")
    def test_admin_clean_up_keeps_marks_of_live_mail(self):
        body = '\n'.join(rpg('OVADM'))
        self.assertRegex(body, r'MKEY\s+CHAIN\(N\)\s+MAILREC\s+C\s+IF\s+%FOUND\(OVMAILP\)\s+C\s+UNLOCK\s+OVMDELP\s+C\s+ELSE\s+C\s+DELETE\s+MDELREC')
    def test_chat_keys(self):
        # F7 = up into older lines, F8 = down to newer; no roll keys
        self.assertNotIn('ROLLUP', '\n'.join(SRC['OVCHAT.DDS']))
        body = text('OVCHAT')
        self.assertRegex(body, r"\*IN07 = \*ON MORE = '1' OFFS = OFFS \+ 19")
        self.assertRegex(body, r"\*IN08 = \*ON OFFS = OFFS - 19")
        # history keeps the user 'here' without reloading the lines
        self.assertRegex(body, r"OFFS > 0 KEEP = '1'")
        self.assertRegex(body, r"KEEP = '0' LOADC")
    def test_admin_programs_check_their_caller(self):
        # calling an admin program directly must not get round the menu
        for p in ['OVADM', 'OVUSRM', 'OVGRPM', 'OVLOGV', 'OVSTAT']:
            self.assertRegex(text(p), r"PGMUSR\s+CHAIN\(N\)\s+USERREC|NOT %FOUND\(OVUSERP\) OR USADM <> 'Y' OR USSTAT <> 'A'", p)
            self.assertIn("NOT %FOUND(OVUSERP) OR USADM <> 'Y' OR USSTAT <> 'A'", text(p), p)
        self.assertIn('LMTCPB(*YES)', text('OVUSRM'))
    def test_post_bounds(self):
        body = text('OVPOST')
        # the editor's last screen starts at 200 - 17 + 1, so line 200 is reachable
        self.assertIn('TOPL < 184 TOPL = TOPL + 17 TOPL > 184 TOPL = 184', body)
        # the reader shows the topic as one text; it reads only the lines on
        # the screen, one CHAIN each, so no array limits the topic's length
        r = sr('OVPOST', 'RENDER')
        self.assertRegex(r, r'KEYL\s+CHAIN\(N\)\s+PSTLREC')
        self.assertNotIn('TXT(', r)
        self.assertIn("TAG = 'FIRST POST'", text('OVPOST')); self.assertIn("TAG = 'LAST POST'", text('OVPOST'))
        self.assertIn('MORE BELOW', text('OVPOST'))
        self.assertIn('TOPV + 18 <= NBUF TOPV = TOPV + 18', body)
        # a reply to a deleted topic is refused
        self.assertRegex(sr('OVPOST', 'WRPOST'), r"KEY2T\s+CHAIN\(N\)\s+TOPREC\s+C\s+EVAL\s+TRIES = 0\s+C\s+EVAL\s+\*IN50 = \*ON\s+C\s+IF\s+NOT %FOUND\(OVTOPP\)")
        # a reused topic number starts clean
        self.assertRegex(sr('OVPOST', 'WRTOP'), r"DELETE\s+POSTREC[\s\S]*EXSR\s+WRPOST")
    def test_mail_mark_written_under_lock(self):
        d = sr('OVMAIL', 'DELMINE'); e = d[d.index('ELSE'):]
        self.assertLess(e.index('WRITE     MDELREC'), e.index('UPDATE    MAILREC'))
        self.assertLess(e.index('WRITE     MDELREC'), e.index('UNLOCK    OVMAILP'))
    def test_chat_online_line_and_mailbox_tab(self):
        self.assertIn("CHWHO = 'Online: ' + WHOL", text('OVCHAT'))
        tab = [l for l in SRC['OVMAIL.DDS'] if l[18:28].strip() == 'LTB1'][0]
        self.assertGreaterEqual(int(tab[29:34]), 18)
    def test_chat_refresh_leaves_the_say_line_alone(self):
        # the record the timer rewrites has no input field; the Say line is
        # its own record, written only on a full redraw
        L = SRC['OVCHAT.DDS']; rec = None; inp = {}
        for l in L:
            if len(l) > 16 and l[16] == 'R': rec = l[18:28].strip(); continue
            if rec and len(l) > 37 and l[18:28].strip() and l[37] in 'IB': inp.setdefault(rec, []).append(l[18:28].strip())
        self.assertNotIn('CHATSCR', inp)
        self.assertEqual(inp.get('SAYREC'), ['CHSAY'])
        body = '\n'.join(rpg('OVCHAT'))
        # refresh: PUTOVR + INVITE on CHATSCR, and nothing else written
        self.assertRegex(body, r"EVAL\s+\*IN47 = \*ON\s+C\s+WRITE\s+CHATSCR\s+C\s+ENDIF")
        # a typed line is cleared only once it has been sent
        self.assertRegex(text('OVCHAT'), r"WRITE\s+CHATREC|CHATREC CHSAY = \*BLANKS")
    def test_karma_once_per_post(self):
        # the UNIQUE key of OVKGIVP is giver + post, and the WRITE refuses a second point
        dds = SRC['OVKGIVP.DDS']
        self.assertTrue(any(l[44:].strip() == 'UNIQUE' for l in dds))
        self.assertEqual([l[18:28].strip() for l in dds if l[16] == 'K'], ['KGFROM', 'KGCONF', 'KGTOP', 'KGPOST'])
        k = sr('OVPOST', 'KARMA')
        self.assertRegex(k, r"WRITE\s+KGIVREC\s+50\s+C\s+IF\s+\*IN50 = \*ON")
        self.assertIn('OVKGIVP', ns['PFS'])
if __name__ == '__main__':
    unittest.main(verbosity=2)
