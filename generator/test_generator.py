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
                'OVDOC', 'OVDOCP', 'OVDOCLP', 'DOCREC', 'OVSHEET', 'OVSHTP', 'OVSHCP', 'SHTREC',
                # and games and the office cat
                'OVGAME', 'OVCAT', 'OVCATP', 'OVSCORP', 'CATREC', 'SCORREC', 'TETRIS',
                # and tasks and the phone book: only the notepad is left
                'OVTASK', 'OVTASKP', 'TASKREC', 'NTASKN', 'OVPHON', 'OVPHONP', 'PHONREC',
                # and distribution groups
                'OVGRPM', 'OVGRPP', 'GRPREC', 'GRNAME', 'GRUSER']
        for n, L in SRC.items():
            if n == 'BLDBBS.CLLE': continue  # deletes the old objects on purpose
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
    def test_menu_notes_only_and_chat_kept(self):
        # option 4 goes straight to the notepad: tasks and phone book are gone
        menu = text('OFFMENU')
        self.assertIn("SELN = 4 PGMNAM = 'OVNOTE'", menu)
        dds = '\n'.join(SRC['OFFMNU.DDS'])
        self.assertIn("' 4. Notes'", dds)
        self.assertNotIn('tasks', dds.lower()); self.assertNotIn('phone book', dds.lower())
        # the group chat stays on the main menu
        self.assertIn("' 2. Group chat'", dds)
        self.assertIn("SELN = 2 PGMNAM = 'OVCHAT'", menu)
    def test_profile_has_city_and_country(self):
        for f, p in (('OFFMNU', 'P'), ('OVUSRM', 'E')):
            dds = '\n'.join(SRC[f + '.DDS'])
            self.assertIn("'City'", dds); self.assertIn("'Country'", dds)
            self.assertNotIn("'Department'", dds); self.assertNotIn("'Phone'", dds)
            self.assertRegex(dds, p + 'CITY'); self.assertRegex(dds, p + 'CTRY')
        # the directory shows the country, but not the city
        d = '\n'.join(SRC['OVUSRL.DDS'])
        self.assertIn('Country', d); self.assertNotIn('City', d); self.assertNotIn('Department', d)
        # the layout of the user file must not change (level check CPF4131)
        self.assertEqual([l[18:28].strip() for l in SRC['OVUSERP.DDS'] if len(l) > 28 and l[16] == ' '],
                         ['USUSER', 'USNAME', 'USDEPT', 'USPHON', 'USADM', 'USSTAT', 'USLAST', 'USCRT'])
        # removing a user removes the city and country too
        self.assertRegex('\n'.join(rpg('OVUSRM')), r'DELETE\s+LOCREC')
    def test_menu_has_no_printed_output(self):
        self.assertNotIn('Printed output', '\n'.join(SRC['OFFMNU.DDS']))
        menu = text('OFFMENU')
        self.assertNotIn("'WRKSPLF'", menu.split('SUBMNU')[0])
        self.assertIn('SELN = 7 PROFIL', menu); self.assertIn("SELN = 8 ISADM = 'Y' PGMNAM = 'OVADM'", menu)
    def test_admin_menu_rows_match_the_screen(self):
        # option n is on row 5 + n, which is how the cursor picks it
        rows = {}
        for l in SRC['OVADM.DDS']:
            m = re.match(r"'\s*(\d+)\. ", l[44:].strip()) if len(l) > 44 else None
            if m and l[38:41].strip(): rows[int(m.group(1))] = int(l[38:41])
        self.assertEqual(rows, {k: 5 + k for k in range(1, 12)})
        t = text('OVADM')
        self.assertIn('CSRROW >= 6 AND CSRROW <= 16 SELN = CSRROW - 5', t)
        self.assertNotIn('OVGRPM', t)
        for k, what in ((1, "PGMNAM = 'OVUSRM'"), (2, "PGMNAM = 'OVLOGV'"), (3, "PGMNAM = 'OVSTAT'"), (4, 'PURGE'), (5, 'NOTICE'),
                        (6, "CMD = 'DSPSYSSTS'"), (7, "CMD = 'WRKACTJOB'"), (8, "CMD = 'WRKDSKSTS'"), (9, "CMD = 'WRKSPLF SELECT(*ALL)'"),
                        (10, "CMD = 'DSPMSG MSGQ(QSYSOPR)'"), (11, "PGMNAM = 'OVCONF'")):
            self.assertIn('SELN = %d %s' % (k, what), t)
    def test_send_to_a_user_or_all(self):
        for p in ('OVMSGS', 'OVMAIL'):
            s = sr(p, 'SENDTO')
            self.assertRegex(s, r"IF\s+TOU = 'ALL'"); self.assertRegex(s, r'TOU\s+CHAIN\s+USERREC')
            self.assertNotIn('group', (text(p) + '\n'.join(SRC[p + '.DDS'])).lower())
    def test_notes_screen_is_plain(self):
        # Work with Notes looks like an OS/400 list: no frame, dots or colons
        L = SRC['OVNOTE.DDS']; on = False; consts = []
        for l in L:
            if len(l) > 16 and l[16] == 'R': on = l[18:28].strip() == 'NLIST'; continue
            if on and l[44:45] == "'": consts.append(l[44:].strip())
        self.assertIn("'Work with Notes'", consts)
        for c in consts:
            self.assertNotIn('+---', c); self.assertNotIn(' o  o', c)
            self.assertNotIn(c, ("'|'", "':'"))
        self.assertNotIn('COLOR(YLW)', '\n'.join(L))
    def test_menu_programs_exist(self):
        menu = '\n'.join(rpg('OFFMENU') + rpg('OVADM'))
        for pgm in re.findall(r"PGMNAM = '(\w+)'", menu) + re.findall(r"SP\(\d\) = '(OV\w+)'", menu):
            self.assertIn(pgm, ns['PG'], pgm)
    def test_build_script_makes_everything(self):
        b = '\n'.join(SRC['BLDBBS.CLLE'])
        for f in ['OVCONFP', 'OVTOPP', 'OVPOSTP', 'OVPSTLP', 'OVVOTEP', 'OVKARMP', 'OVONLP']:
            self.assertIn('CRTPF      FILE(OFFICE/%s)' % f, b)
        for d in ['OVCONF', 'OVTOPC', 'OVPOST', 'OVCHAT']:
            self.assertIn('CRTDSPF    FILE(OFFICE/%s)' % d, b)
            self.assertIn('CRTBNDRPG  PGM(OFFICE/%s)' % d, b)
        self.assertIn('DLTPGM     PGM(OFFICE/OVCAL)', b)
        self.assertIn('DLTPGM     PGM(OFFICE/OVGAME)', b); self.assertIn('DLTPGM     PGM(OFFICE/OVCAT)', b)
        self.assertIn('DLTPGM     PGM(OFFICE/OVDOC)', b); self.assertIn('DLTPGM     PGM(OFFICE/OVSHEET)', b)
        self.assertNotIn('DLTF       FILE(OFFICE/OVDOCP)', b, 'document data must be kept')
        self.assertNotIn('DLTF       FILE(OFFICE/OVCALP)', b, 'calendar data must be kept')
        self.assertIn('DLTPGM     PGM(OFFICE/BLDOFF)', b, 'the old build program is removed')
        self.assertIn('DLTPGM     PGM(OFFICE/OVTASK)', b); self.assertIn('DLTPGM     PGM(OFFICE/OVPHON)', b)
        self.assertNotIn('DLTF       FILE(OFFICE/OVTASKP)', b, 'task data must be kept')
        self.assertNotIn('DLTF       FILE(OFFICE/OVPHONP)', b, 'phone book data must be kept')
        self.assertIn('DLTPGM     PGM(OFFICE/OVGRPM)', b); self.assertIn('DLTF       FILE(OFFICE/OVGRPM)', b)
        self.assertNotIn('OVGRPP', b, 'group data must be kept')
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
        b = '\n'.join(SRC['BLDBBS.CLLE'])
        # GO OFFICE/BBS opens the board, and the old OFFICE/OFFICE still does
        self.assertIn('CRTMNU     MENU(OFFICE/BBS) TYPE(*PGM) PGM(OFFICE/OFFMNUC)', b)
        self.assertIn('CRTMNU     MENU(OFFICE/OFFICE) TYPE(*PGM) PGM(OFFICE/OFFMNUC)', b)
        self.assertIn('Type GO OFFICE/BBS', b)
        self.assertIn('INLMNU(OFFICE/BBS)', text('OVUSRM'))
        for l in SRC['BLDBBS.CLLE']: self.assertLessEqual(len(l), 80, l)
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
    def test_admin_programs_check_their_caller(self):
        # calling an admin program directly must not get round the menu
        for p in ['OVADM', 'OVUSRM', 'OVLOGV', 'OVSTAT']:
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
    def test_karma_once_per_post(self):
        # the UNIQUE key of OVKGIVP is giver + post, and the WRITE refuses a second point
        dds = SRC['OVKGIVP.DDS']
        self.assertTrue(any(l[44:].strip() == 'UNIQUE' for l in dds))
        self.assertEqual([l[18:28].strip() for l in dds if l[16] == 'K'], ['KGFROM', 'KGCONF', 'KGTOP', 'KGPOST'])
        k = sr('OVPOST', 'KARMA')
        self.assertRegex(k, r"WRITE\s+KGIVREC\s+50\s+C\s+IF\s+\*IN50 = \*ON")
        self.assertIn('OVKGIVP', ns['PFS'])
    def test_karma_records_go_with_their_topic(self):
        # deleting a topic or conference, and reusing a topic number, clears
        # the who-gave-karma records, so a new topic starts clean
        self.assertRegex(sr('OVTOPC', 'DELTOP'), r"KGCONF = KCONF AND KGTOP = KTOP\s+C\s+DELETE\s+KGIVREC")
        self.assertRegex(sr('OVPOST', 'WRTOP'), r"KGCONF = KCONF AND KGTOP = KTOP\s+C\s+DELETE\s+KGIVREC")
        self.assertRegex(sr('OVCONF', 'DELCNF'), r"KGCONF = KCONF\s+C\s+DELETE\s+KGIVREC")
    def test_overlay_records_never_share_a_row(self):
        # a record covers its first to its last row; writing an OVERLAY record
        # deletes any record on the screen that shares one of those rows
        for n, L in SRC.items():
            if not n.endswith('.DDS') or n[:-4] not in ns['DSP']: continue
            recs, rec, ov = {}, None, set()
            for l in L:
                if len(l) > 16 and l[16] == 'R':
                    rec = l[18:28].strip(); recs[rec] = []
                    if 'OVERLAY' in l: ov.add(rec)
                    continue
                if rec and len(l) > 43 and l[6] != '*' and l[38:41].strip(): recs[rec].append(int(l[38:41]))
                if rec and 'OVERLAY' in l[44:]: ov.add(rec)
            ov = [r for r in ov if recs.get(r)]
            for i, a in enumerate(ov):
                for b in ov[i + 1:]:
                    ra, rb = recs[a], recs[b]
                    self.assertTrue(max(ra) < min(rb) or max(rb) < min(ra), (n, a, b, (min(ra), max(ra)), (min(rb), max(rb))))
    def test_chat_history_is_only_what_people_wrote(self):
        body = text('OVCHAT')
        # no joined/left lines are written, and old ones are skipped
        self.assertNotIn("CHFROM = '*'  CHATREC", body)
        self.assertNotIn('joined the chat', body); self.assertNotIn('left the chat', body)
        l = sr('OVCHAT', 'LOADC')
        self.assertRegex(l, r"IF\s+CHFROM <> '\*'\s+C\s+EVAL\s+SKIP = SKIP - 1")
        self.assertRegex(l, r"IF\s+CHFROM <> '\*'\s+C\s+MOVE\s+CHSTMP")
    def test_chat_history_moves_only_on_a_key(self):
        # for now the timed refresh never reloads the history (CHATAUTO off):
        # after status 1331 KEEP is set without looking at OFFS
        body = '\n'.join(rpg('OVCHAT'))
        m = re.search(r"IF\s+%STATUS\(OVCHAT\) = 1331(.*?)ELSE", body, re.S)
        self.assertIsNotNone(m)
        self.assertRegex(m.group(1), r"EVAL\s+KEEP = '1'")
        self.assertNotIn('OFFS', m.group(1))
        # a key still reloads it: LOADC runs whenever KEEP is off
        self.assertRegex(body, r"IF\s+KEEP = '0'\s+C\s+EXSR\s+LOADC")
    def test_chat_refresh_keeps_what_is_typed(self):
        dds = SRC['OVCHAT.DDS']
        rec = [l for l in dds if l[16] == 'R' and l[18:28].strip() == 'CHATSCR'][0]
        i = dds.index(rec); kws = ' '.join(l[44:] for l in dds[i:i + 6])
        for kw in ('INVITE', 'OVERLAY', 'PUTOVR'): self.assertIn(kw, kws)
        # the Say field is sent over only under indicator 48 (after a send)
        k = [n for n, l in enumerate(dds) if l[18:28].strip() == 'CHSAY'][0]
        self.assertTrue(any('48' in l[7:16] and 'OVRDTA' in l for l in dds[k + 1:k + 4]))
        self.assertFalse(any('DSPATR(PC)' in l for l in dds[k:k + 4]))
        body = '\n'.join(rpg('OVCHAT'))
        self.assertRegex(body, r"WRITE\(E\)\s+CHATSCR")
        self.assertRegex(body, r"READ\(E\)\s+OVCHAT")
        t = text('OVCHAT')
        self.assertIn("CLEAR = '1' CHSAY = *BLANKS *IN48 = *ON", t)
        # the chat waits for a key while CHATAUTO is off: no timed rewrite
        # moves the cursor back to the start of the Say field
        wr = 'WAITRCD(2)' if ns['CHATAUTO'] else 'WAITRCD(*NOMAX)'
        self.assertIn(wr + ' DFRWRT(*NO) RSTDSP(*YES)', '\n'.join(SRC['BLDBBS.CLLE']))
        self.assertRegex(t, r"\*IN07 = \*ON MORE = '1' OFFS = OFFS \+ 19")
        self.assertRegex(t, r"\*IN08 = \*ON OFFS = OFFS - 19")
        self.assertIn("CHWHO = 'Online: ' + WHOL", t)
    def test_menu_cursor_rows_match_the_screen(self):
        # the options are on rows 5-12 and Sign off on row 14
        rows = {}
        for l in SRC['OFFMNU.DDS']:
            m = re.match(r"'\s*(\d+)\. ", l[44:].strip()) if len(l) > 44 else None
            if m and l[38:41].strip(): rows[int(m.group(1))] = int(l[38:41])
        self.assertEqual(rows, {**{k: 4 + k for k in range(1, 9)}, 90: 14})
        t = text('OFFMENU')
        self.assertIn('CSRROW >= 5 AND CSRROW <= 12 SELN = CSRROW - 4', t)
        self.assertIn('CSRROW = 14 SELN = 90', t)
if __name__ == '__main__':
    unittest.main(verbosity=2)
