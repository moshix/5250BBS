# ---------------- data files ----------------
pf('OVUSERP', 'USERREC', [A('USUSER', 10), A('USNAME', 30), A('USDEPT', 20), A('USPHON', 20), A('USADM', 1), A('USSTAT', 1), Z('USLAST'), Z('USCRT')], ['USUSER'])
# where each user is from.  A file of its own, because adding fields to OVUSERP
# would stop existing installations at a level check.  USDEPT and USPHON in
# OVUSERP are no longer shown or filled in; they stay for the same reason.
pf('OVLOCP', 'LOCREC', [A('LCUSER', 10), A('LCCITY', 20), A('LCCTRY', 20)], ['LCUSER'], unique=True)
pf('OVLOGP', 'LOGREC', [Z('LGSTMP'), A('LGUSER', 10), A('LGAPP', 10), A('LGACT', 10), A('LGTEXT', 60)], ['LGSTMP'])
pf('OVMSGP', 'MSGREC', [Z('MGSTMP'), A('MGTO', 10), A('MGFROM', 10), A('MGSTAT', 1), A('MGTEXT', 72)], ['MGSTMP', 'MGTO'])
pf('OVMAILP', 'MAILREC', [Z('MMSTMP'), A('MMTO', 10), A('MMFROM', 10), A('MMSTAT', 1), A('MMSUBJ', 50)] + [A('MMB%d' % i, 72) for i in range(1, 9)], ['MMSTMP', 'MMTO'])
# a memo is one OVMAILP record per recipient.  When the sender (DXWHO = S)
# or the recipient (R) deletes their copy, a mark goes here and the memo is
# hidden from them only; the memo itself goes when both have deleted it.
pf('OVMDELP', 'MDELREC', [Z('DXSTMP'), A('DXTO', 10), A('DXWHO', 1), Z('DXWHEN')], ['DXSTMP', 'DXTO', 'DXWHO'], unique=True)
pf('OVNOTEP', 'NOTEREC', [A('NTUSER', 10), Z('NTSTMP'), A('NTTEXT', 72)], ['NTUSER', 'NTSTMP'])
# ---- bulletin board: conferences hold topics, topics hold posts ----
# CFNTOP and CFLAST (and TPNPST, TPLAST) are kept up to date by the programs
# that add and delete, so the lists never have to count anything.
pf('OVCONFP', 'CONFREC', [N('CFID', 5), A('CFNAME', 30), A('CFDESC', 60), A('CFBY', 10), Z('CFSTMP'), N('CFNTOP', 5), Z('CFLAST')], ['CFID'], unique=True)
pf('OVTOPP', 'TOPREC', [N('TPCONF', 5), N('TPID', 5), A('TPSUBJ', 50), A('TPBY', 10), Z('TPSTMP'), Z('TPLAST'), A('TPLBY', 10), N('TPNPST', 5)],
   ['TPCONF', 'TPID'], unique=True)
pf('OVPOSTP', 'POSTREC', [N('PSCONF', 5), N('PSTOP', 5), N('PSID', 5), A('PSBY', 10), Z('PSSTMP'), Z('PSEDTS'), N('PSNLIN', 5),
   N('PSLIKE', 5), N('PSDISL', 5)], ['PSCONF', 'PSTOP', 'PSID'], unique=True)
pf('OVPSTLP', 'PSTLREC', [N('PLCONF', 5), N('PLTOP', 5), N('PLPOST', 5), N('PLSEQ', 5), A('PLTEXT', 76)], ['PLCONF', 'PLTOP', 'PLPOST', 'PLSEQ'], unique=True)
# one record per reader per post: VTVOTE is L, D or blank; VTKARM is Y once
# the reader has given the author a karma point for that post
pf('OVVOTEP', 'VOTEREC', [N('VTCONF', 5), N('VTTOP', 5), N('VTPOST', 5), A('VTUSER', 10), A('VTVOTE', 1), A('VTKARM', 1), Z('VTSTMP')],
   ['VTCONF', 'VTTOP', 'VTPOST', 'VTUSER'], unique=True)
# one record per giver and post: a reader gives the author of a post at
# most one karma point for that post
pf('OVKGIVP', 'KGIVREC', [A('KGFROM', 10), N('KGCONF', 5), N('KGTOP', 5), N('KGPOST', 5), A('KGTO', 10), Z('KGSTMP')],
   ['KGFROM', 'KGCONF', 'KGTOP', 'KGPOST'], unique=True)
pf('OVKARMP', 'KARMREC', [A('KAUSER', 10), N('KAPTS', 7), Z('KALAST')], ['KAUSER'], unique=True)
# CHATAUTO: True makes the group chat refresh itself every two seconds (a
# timed READ, WAITRCD(2)).  For now it is False: every timed refresh rewrote
# the screen and put the cursor back at the start of the Say field, so the
# chat waits for a key instead (WAITRCD(*NOMAX)) and shows new lines when
# the user presses Enter, F5, F7 or F8.
CHATAUTO = False
# who is in the group chat: each chat screen stamps ONSTMP when it is shown.
# Without the timer that happens only on a key, so the window is longer.
ONLSEC = 30 if CHATAUTO else 900
pf('OVONLP', 'ONLREC', [A('ONUSER', 10), Z('ONSTMP')], ['ONUSER'], unique=True)
# printer file
SRC['OVPRTF.DDS'] = ['     A* OVPRTF - 5250BBS report printer file',
  dds(typ='R', name='PHEAD', kw='SKIPB(3)'), K('SPACEA(2)'),
  dds(name='PTITLE', length=60, dtype='A', pos=1), dds(pos=70, kw='DATE EDTCDE(Y)'), dds(pos=82, kw='TIME'),
  dds(pos=95, kw="'Page'"), dds(pos=100, kw='PAGNBR EDTCDE(Z)'),
  dds(typ='R', name='PLINE', kw='SPACEA(1)'), dds(name='PTEXT', length=100, dtype='A', pos=1)]
FIELDS['OVPRTF'] = {'PTITLE', 'PTEXT'}; RECS['OVPRTF'] = {'PHEAD', 'PLINE'}
def hdr(P, hid, fk=None):
    s = "EVAL HDRID = '%s'\nEXSR HDR\nEVAL %sHDR = HDRLN\n" % (hid, P)
    return s + ("EVAL %sFK = 'F1=Help   %s'\n" % (P, fk) if fk else '')
def log(act, txt): return "EVAL LACT = '%s'\nEVAL LTXT = %s\nEXSR LOGIT\n" % (act, txt)
def pl(expr): return "EVAL PACT = 'L'\nEVAL PTXT = %s\nEXSR PRT\n" % expr
def popen(expr): return "EVAL PACT = 'O'\nEVAL PTXT = %s\nEXSR PRT\n" % expr
PCLOSE = "EVAL PACT = 'C'\nEXSR PRT\nEVAL MSG = 'Printed.  The printout is in your output queue.'\n"
# City and country live in OVLOCP, and a user enrolled before that file existed
# has no record there.  getloc gives blanks for them; putloc adds the record the
# first time.  A WRITE that finds the record just added by someone else sets
# indicator 50 instead of ending the program.
def getloc(user, city, ctry):
    return ("EVAL %s = *BLANKS\nEVAL %s = *BLANKS\n%s | CHAIN(N) | LOCREC\nIF %%FOUND(OVLOCP)\nEVAL %s = LCCITY\nEVAL %s = LCCTRY\nENDIF\n"
            % (city, ctry, user, city, ctry))
def putloc(user, city, ctry):
    return ("%s | CHAIN | LOCREC\nEVAL LCUSER = %s\nEVAL LCCITY = %%TRIML(%s)\nEVAL LCCTRY = %%TRIML(%s)\nIF %%FOUND(OVLOCP)\n | UPDATE | LOCREC\n"
            "ELSE\n | WRITE | LOCREC | | 50\nEVAL *IN50 = *OFF\nENDIF\n" % (user, user, city, ctry))
def paged(n=10):
    # opens an IF that is true when match NMATCH falls on this page; ROW is its row
    return "\nIF NMATCH > BASE AND NMATCH <= BASE + %s\nEVAL ROW = NMATCH - BASE\n" % n
PAGED = paged()
# ---------------- helpers: OVLOG, OVPRT ----------------
MIN = [D('PSDS', 'SDS'), D(' PGMUSR', '', 263, frm=254)]
small('OVLOG', [F('OVLOGP', 'U', 'A', True, 'DISK')], MIN + [S('PA1', 10), S('PA2', 10), S('PA3', 60)], """
*ENTRY | PLIST
 | PARM | | PA1
 | PARM | | PA2
 | PARM | | PA3
 | TIME | | LGSTMP
EVAL LGUSER = PGMUSR
EVAL LGAPP = PA1
EVAL LGACT = PA2
EVAL LGTEXT = PA3
 | WRITE | LOGREC
 | RETURN
""", ['OVLOGP'])
small('OVPRT', [F('OVPRTF', 'O', ' ', False, 'PRINTER', 'OFLIND(*IN90) USROPN', desig=' ')], [S('PA1', 1), S('PA2', 100)], """
*ENTRY | PLIST
 | PARM | | PA1
 | PARM | | PA2
SELECT
WHEN PA1 = 'O'
IF NOT %OPEN(OVPRTF)
 | OPEN | OVPRTF
ENDIF
EVAL PTITLE = PA2
 | WRITE | PHEAD
WHEN PA1 = 'L'
IF *IN90 = *ON
 | WRITE | PHEAD
EVAL *IN90 = *OFF
ENDIF
EVAL PTEXT = PA2
 | WRITE | PLINE
WHEN PA1 = 'C'
IF %OPEN(OVPRTF)
 | CLOSE | OVPRTF
ENDIF
ENDSL
 | RETURN
""", ['OVPRTF'])
# ---------------- OVUSRL: the user directory ----------------
# A full screen, not a window: some emulators draw a window's border as
# blanks and do not clear the screen under it.  Main menu option 6 shows it,
# and F4 on any To field opens it to pick a user (returned in PSEL).
NUSR = 15
s = Scr('OVUSRL'); s.rec('LKSCR')
s.f('LKHDR', 78, 'O', 1, 2, 'DSPATR(HI)'); s.ctr(2, 'U S E R   D I R E C T O R Y', 'DSPATR(HI)')
s.t(3, 3, 'Find . . .'); s.f('LKFND', 30, 'B', 3, 14, 'CHECK(LC)', 'DSPATR(UL)')
s.t(3, 47, 'part of a user ID or name', 'COLOR(BLU)')
s.f('LKTTL', 50, 'O', 4, 3, 'DSPATR(HI)')
s.t(5, 3, 'Opt ' + 'User ID'.ljust(11) + 'Name'.ljust(31) + 'Country'.ljust(21) + 'Karma', 'COLOR(BLU)')
for i in range(1, NUSR + 1): s.f('LKO%02d' % i, 1, 'I', 5 + i, 3, 'DSPATR(UL)'); s.f('LKL%02d' % i, 72, 'O', 5 + i, 7)
s.f('LKMSG', 74, 'O', 21, 3, 'DSPATR(HI)')
s.t(22, 2, 'Any letter beside a user, or the cursor on one, and Enter picks the user.', 'COLOR(BLU)')
s.t(23, 2, 'F1=Help  F3=Exit  F7/F8=Page  F12=Cancel', 'COLOR(BLU)'); s.save()
prog('OVUSRL', [('OVUSERP', 'I'), ('OVKARMP', 'I'), ('OVLOCP', 'I')], 'OVUSRL',
 arrds('LKLA', 'LKL', 72, ['LKL%02d' % i for i in range(1, NUSR + 1)]) + arrds('LKOA', 'LKO', 1, ['LKO%02d' % i for i in range(1, NUSR + 1)]) +
 [S('KU', 10, kw='DIM(%d)' % NUSR), S('PSEL', 10), S('ULINE', 60), S('WKARM', 7), S('WCTRY', 20)], """
*ENTRY | PLIST
 | PARM | | PSEL
EVAL PSEL = *BLANKS
DOW *IN03 = *OFF AND *IN12 = *OFF
EXSR LOAD
IF PGNO > 0 AND BASE >= NMATCH
EVAL PGNO = 0
EXSR LOAD
ENDIF
EVAL HDRID = 'BBSUSERS'
EXSR HDR
EVAL LKHDR = HDRLN
EVAL LKTTL = %CHAR(NMATCH) + ' user(s)'
EVAL LKMSG = MSG
EVAL MSG = *BLANKS
 | EXFMT | LKSCR
EXSR CSR
EVAL UNEED = %TRIML(LKFND)
LCASE:UCASE | XLATE | UNEED | UNEED
IF *IN03 = *ON OR *IN12 = *ON
LEAVE
ENDIF
IF *IN07 = *ON
IF PGNO > 0
EVAL PGNO = PGNO - 1
ENDIF
ITER
ENDIF
IF *IN08 = *ON
IF BASE + """ + str(NUSR) + """ < NMATCH
EVAL PGNO = PGNO + 1
ENDIF
ITER
ENDIF
* the list starts on row 6; the cursor picks a user when it is on a line
EVAL CSRSEL = CSRROW - 5
IF CSRSEL < 1 OR CSRSEL > NSHOW
EVAL CSRSEL = 0
ENDIF
1 | DO | NSHOW | ROW
IF LKO(ROW) <> *BLANK AND PSEL = *BLANKS
EVAL PSEL = KU(ROW)
ENDIF
 | ENDDO
IF PSEL = *BLANKS AND CSRSEL > 0
EVAL PSEL = KU(CSRSEL)
ENDIF
IF PSEL <> *BLANKS
LEAVE
ENDIF
ENDDO
EVAL *INLR = *ON
LOAD | BEGSR
EVAL LKLA = *BLANKS
EVAL LKOA = *BLANKS
EVAL NMATCH = 0
EVAL BASE = PGNO * """ + str(NUSR) + """
*LOVAL | SETLL | USERREC
 | READ | USERREC
DOW NOT %EOF(OVUSERP)
EVAL ULINE = USUSER + ' ' + USNAME
LCASE:UCASE | XLATE | ULINE | ULINE
IF USSTAT = 'A' AND (UNEED = *BLANKS OR %SCAN(%TRIMR(UNEED):ULINE) > 0)
EVAL NMATCH = NMATCH + 1
""" + paged(NUSR) + """
EVAL WKARM = '0'
USUSER | CHAIN | KARMREC
IF %FOUND(OVKARMP)
EVAL WKARM = %CHAR(KAPTS)
ENDIF
* users who have not filled in their profile yet have no OVLOCP record
EVAL WCTRY = *BLANKS
USUSER | CHAIN | LOCREC
IF %FOUND(OVLOCP)
EVAL WCTRY = LCCTRY
ENDIF
EVAL LKL(ROW) = USUSER + ' ' + USNAME + ' ' + WCTRY + ' ' + WKARM
EVAL KU(ROW) = USUSER
ENDIF
ENDIF
 | READ | USERREC
ENDDO
""" + shown(NUSR) + """
 | ENDSR
""")
# ---------------- OFFMENU ----------------
# The main menu of the board.  The counts beside the options are worked out
# again each time the menu is shown (COUNTS).
MOPTS = [' 1. Conferences', ' 2. Group chat', ' 3. Mail and messages', ' 4. Notes',
    ' 5. Search posts', ' 6. User directory', ' 7. My profile', ' 8. Administration']
s = Scr('OFFMNU'); s.rec('MNUREC')
s.f('MHDR', 78, 'O', 1, 2, 'DSPATR(HI)')
s.ctr(2, 'Bulletin Board System for OS/400', 'DSPATR(HI)')
s.t(3, 3, 'Select one of the following:'); s.f('MLAST', 33, 'O', 3, 46, 'COLOR(BLU)')
for i, tx in enumerate(MOPTS): s.t(5 + i, 8, tx)
# what is waiting: beside Conferences, Group chat, Mail and My profile
for n, ln in (('MI01', 5), ('MI02', 6), ('MI03', 7), ('MI05', 11)): s.f(n, 20, 'O', ln, 41, 'DSPATR(HI)')
s.t(14, 8, '90. Sign off')
s.f('MSGN', 52, 'O', 21, 27); s.t(21, 3, 'Selection . . .'); s.f('MSEL', 3, 'B', 21, 20, 'DSPATR(UL)')
s.f('MMSG', 74, 'O', 22, 3, 'DSPATR(HI)'); s.f('MFKEY', 78, 'O', 23, 2, 'COLOR(BLU)')
s.edit('PROF', 'P'); s.t(3, 3, 'Other people see your name and country in the user directory.', 'COLOR(BLU)')
s.inp('Your name', 'PNAME', 30, 5); s.inp('City', 'PCITY', 20, 7); s.inp('Country', 'PCTRY', 20, 9)
s.inp('Pop-up messages', 'PPOP', 1, 11, lc=False); s.t(11, 37, 'Y = show at once, N = wait quietly', 'COLOR(BLU)')
s.rec('SUBM'); s.f('SBHDR', 78, 'O', 1, 2, 'DSPATR(HI)'); s.f('SBTTL', 40, 'O', 3, 21, 'DSPATR(HI)')
s.t(5, 3, 'Select one of the following:')
for i in range(1, 7): s.f('SO%d' % i, 36, 'O', 6 + i, 8); s.f('SC%d' % i, 16, 'O', 6 + i, 46, 'DSPATR(HI)')
s.t(20, 3, 'Selection . . .'); s.f('SSEL', 2, 'B', 20, 20, 'DSPATR(UL)')
s.f('SBMSG', 74, 'O', 22, 3, 'DSPATR(HI)'); s.f('SBFK', 78, 'O', 23, 2, 'COLOR(BLU)')
s.save()
prog('OFFMENU', [('OVUSERP', 'U'), ('OVMSGP', 'I'), ('OVMAILP', 'I'), ('OVTOPP', 'I'), ('OVONLP', 'I'), ('OVKARMP', 'I'), ('OVLOCP', 'U')], 'OFFMNU',
 arrds('SOA', 'SO', 36, ['SO%d' % i for i in range(1, 7)]) + arrds('SCA', 'SC', 16, ['SC%d' % i for i in range(1, 7)]) +
 [S('SP', 10, kw='DIM(6)'), S('SUBK', 5, 0), S('NOPT', 5, 0), S('WTITL', 40), S('NMSGN', 5, 0), S('NMAILN', 5, 0),
  S('NNEWT', 5, 0), S('NHERE', 5, 0), S('MYKARM', 7, 0), S('K', 5, 0), S('LASTV', 'Z'), S('CUTOFF', 'Z'), S('FIRST', 1),
  S('SEL', 3), S('SELN', 5, 0), S('PGMNAM', 10), S('ISADM', 1), S('WADM', 1), S('DMSG', 52), S('ACC', 14)], """
EVAL LAPP = 'MENU'
EVAL FIRST = '0'
PGMUSR | CHAIN | USERREC
IF NOT %FOUND(OVUSERP)
*LOVAL | SETLL | USERREC
 | READ(N) | USERREC
EVAL WADM = 'N'
IF %EOF(OVUSERP) OR PGMUSR = 'QSECOFR'
EVAL WADM = 'Y'
ENDIF
EVAL USUSER = PGMUSR
EVAL USNAME = PGMUSR
EVAL USDEPT = *BLANKS
EVAL USPHON = *BLANKS
EVAL USADM = WADM
EVAL USSTAT = 'A'
 | TIME | | USCRT
 | TIME | | USLAST
EVAL LASTV = USLAST
EVAL FIRST = '1'
 | WRITE | USERREC
""" + log('ENROLL', "'Enrolled at first use'") + """
ELSE
IF USSTAT = 'D'
 | UNLOCK | OVUSERP
EVAL DMSG = 'Your access to the board has been disabled.'
DMSG | DSPLY
EVAL *INLR = *ON
 | RETURN
ENDIF
* remember the previous visit before stamping this one, so the menu can
* count the topics that have new posts since then
EVAL LASTV = USLAST
 | TIME | | USLAST
 | UPDATE | USERREC
ENDIF
EVAL ISADM = USADM
EVAL MLAST = 'Welcome!  This is your first visit.'
IF FIRST = '0'
 | MOVE | LASTV | WSTMP
EXSR FMTDT
EVAL MLAST = 'Your last visit: ' + WDT
ENDIF
""" + log('SIGNON', "'Opened the main menu'") + """
DOW *IN03 = *OFF
EXSR COUNTS
EVAL HDRID = 'BBSMAIN'
EXSR HDR
EVAL MHDR = HDRLN
EVAL ACC = 'user'
IF ISADM = 'Y'
EVAL ACC = 'administrator'
ENDIF
EVAL MSGN = 'Signed on as ' + %TRIM(PGMUSR) + '.  Access: ' + %TRIM(ACC) + '.'
EVAL MSEL = *BLANKS
EVAL MMSG = MSG
EVAL MFKEY = 'F1=Help   F3=Sign off this menu   F5=Refresh'
EVAL MSG = *BLANKS
 | EXFMT | MNUREC
EXSR CSR
IF *IN03 = *ON OR *IN12 = *ON
LEAVE
ENDIF
EVAL SEL = %TRIML(MSEL)
LCASE:UCASE | XLATE | SEL | SEL
IF SEL = 'X'
LEAVE
ENDIF
* a number typed, or else the line the cursor is on (options on rows 5-12)
EVAL SELN = 0
IF SEL = *BLANKS
IF CSRROW >= 5 AND CSRROW <= 12
EVAL SELN = CSRROW - 4
ENDIF
IF CSRROW = 14
EVAL SELN = 90
ENDIF
ELSE
EVAL NERR = '0'
EVAL NSTR = SEL
EXSR TONUM
EVAL SELN = NVAL
IF NERR = '1'
EVAL SELN = 999
ENDIF
ENDIF
EVAL PGMNAM = *BLANKS
SELECT
WHEN SELN = 0
ITER
WHEN SELN = 1
EVAL PGMNAM = 'OVCONF'
WHEN SELN = 2
EVAL PGMNAM = 'OVCHAT'
WHEN SELN = 3
EVAL SUBK = SELN
EXSR SUBMNU
* only the notepad is left of the organizer, so no submenu for it
WHEN SELN = 4
EVAL PGMNAM = 'OVNOTE'
WHEN SELN = 5
EVAL PGMNAM = 'OVFIND'
WHEN SELN = 6
EXSR LOOKUP
WHEN SELN = 7
EXSR PROFIL
WHEN SELN = 8
IF ISADM = 'Y'
EVAL PGMNAM = 'OVADM'
ELSE
EVAL MSG = 'Administration is for administrators only.'
ENDIF
WHEN SELN = 90
LEAVE
OTHER
EVAL MSG = 'That is not one of the choices.'
ENDSL
IF PGMNAM <> *BLANKS
 | CALL | PGMNAM | | 50
IF *IN50 = *ON
EVAL MSG = 'Program ' + %TRIM(PGMNAM) + ' could not be run.'
EVAL *IN50 = *OFF
ENDIF
ENDIF
ENDDO
""" + log('SIGNOFF', "'Left the main menu'") + """
EVAL *INLR = *ON
* ---- counts shown beside the menu lines ----
COUNTS | BEGSR
EVAL NMSGN = 0
*LOVAL | SETLL | MSGREC
 | READ | MSGREC
DOW NOT %EOF(OVMSGP)
IF MGTO = PGMUSR AND MGSTAT = 'N'
EVAL NMSGN = NMSGN + 1
ENDIF
 | READ | MSGREC
ENDDO
EVAL NMAILN = 0
*LOVAL | SETLL | MAILREC
 | READ | MAILREC
DOW NOT %EOF(OVMAILP)
IF MMTO = PGMUSR AND MMSTAT = 'N'
EVAL NMAILN = NMAILN + 1
ENDIF
 | READ | MAILREC
ENDDO
* topics where someone else has posted since the last visit
EVAL NNEWT = 0
*LOVAL | SETLL | TOPREC
 | READ | TOPREC
DOW NOT %EOF(OVTOPP)
IF TPLAST > LASTV AND TPLBY <> PGMUSR
EVAL NNEWT = NNEWT + 1
ENDIF
 | READ | TOPREC
ENDDO
* people in the group chat: their screen was shown in the last
* """ + str(ONLSEC) + """ seconds
EVAL NHERE = 0
 | TIME | | CUTOFF
 | SUBDUR | """ + str(ONLSEC) + """:*S | CUTOFF
*LOVAL | SETLL | ONLREC
 | READ | ONLREC
DOW NOT %EOF(OVONLP)
IF ONSTMP >= CUTOFF
EVAL NHERE = NHERE + 1
ENDIF
 | READ | ONLREC
ENDDO
EVAL MYKARM = 0
PGMUSR | CHAIN | KARMREC
IF %FOUND(OVKARMP)
EVAL MYKARM = KAPTS
ENDIF
EVAL MI01 = *BLANKS
EVAL MI02 = *BLANKS
EVAL MI03 = *BLANKS
IF NNEWT > 0
EVAL MI01 = %CHAR(NNEWT) + ' with new posts'
ENDIF
IF NHERE > 0
EVAL MI02 = %CHAR(NHERE) + ' chatting now'
ENDIF
IF NMSGN + NMAILN > 0
EVAL MI03 = %CHAR(NMSGN + NMAILN) + ' new'
ENDIF
EVAL MI05 = 'Karma ' + %CHAR(MYKARM)
 | ENDSR
* ---- a submenu: SUBK is the main menu option ----
SUBMNU | BEGSR
DOW 1 = 1
EXSR COUNTS
EVAL SOA = *BLANKS
EVAL SCA = *BLANKS
EVAL SP = *BLANKS
SELECT
WHEN SUBK = 3
EVAL WTITL = 'Mail and messages'
EVAL SO(1) = ' 1. Messages'
EVAL SP(1) = 'OVMSGS'
EVAL SO(2) = ' 2. Mail'
EVAL SP(2) = 'OVMAIL'
EVAL NOPT = 2
IF NMSGN > 0
EVAL SC(1) = %CHAR(NMSGN) + ' new'
ENDIF
IF NMAILN > 0
EVAL SC(2) = %CHAR(NMAILN) + ' new'
ENDIF
ENDSL
EVAL NLEN = %LEN(%TRIM(WTITL))
EVAL SBTTL = *BLANKS
EVAL %SUBST(SBTTL:%DIV(40 - NLEN:2) + 1:NLEN) = %TRIM(WTITL)
EVAL HDRID = 'BBSSUB'
EXSR HDR
EVAL SBHDR = HDRLN
EVAL SSEL = *BLANKS
EVAL SBMSG = MSG
EVAL MSG = *BLANKS
EVAL SBFK = 'F1=Help   F3 or F12=Back to the main menu'
 | EXFMT | SUBM
EXSR CSR
IF *IN03 = *ON OR *IN12 = *ON
LEAVE
ENDIF
EVAL K = 0
IF SSEL <> *BLANKS
EVAL NERR = '0'
EVAL NSTR = %TRIML(SSEL)
EXSR TONUM
EVAL K = NVAL
IF NERR = '1'
EVAL K = 99
ENDIF
ELSE
IF CSRROW >= 7 AND CSRROW <= 6 + NOPT
EVAL K = CSRROW - 6
ENDIF
ENDIF
IF K = 0
ITER
ENDIF
IF K > NOPT
EVAL MSG = 'That is not one of the choices.'
ITER
ENDIF
IF SP(K) = '*SPLF'
EVAL CMD = 'WRKSPLF'
EXSR RUNCMD
EVAL *IN50 = *OFF
ELSE
 | CALL | SP(K) | | 50
IF *IN50 = *ON
EVAL MSG = 'Program ' + %TRIM(SP(K)) + ' could not be run.'
EVAL *IN50 = *OFF
ENDIF
ENDIF
ENDDO
""" + INDOFF + """
 | ENDSR
* ---- my profile ----
PROFIL | BEGSR
PGMUSR | CHAIN(N) | USERREC
EVAL PNAME = USNAME
""" + getloc('PGMUSR', 'PCITY', 'PCTRY') + """
EVAL PPOP = *BLANK
""" + hdr('P', 'OFCPROFILE', 'Enter=Save   F12=Cancel') + """
EVAL PMSG = *BLANKS
 | EXFMT | PROF
IF *IN03 = *OFF AND *IN12 = *OFF AND PNAME <> *BLANKS
PGMUSR | CHAIN | USERREC
IF %FOUND(OVUSERP)
EVAL USNAME = %TRIML(PNAME)
IF PPOP = 'Y' OR PPOP = 'N'
EVAL CMD = 'CHGMSGQ MSGQ(*USRPRF) DLVRY(*NOTIFY)'
IF PPOP = 'Y'
EVAL CMD = 'CHGMSGQ MSGQ(*USRPRF) DLVRY(*BREAK)'
ENDIF
EXSR RUNCMD
EVAL *IN50 = *OFF
ENDIF
 | UPDATE | USERREC
""" + putloc('PGMUSR', 'PCITY', 'PCTRY') + """
EVAL MSG = 'Your profile was saved.'
ENDIF
ENDIF
""" + INDOFF + """
 | ENDSR
"""
)
TABS = """
EVAL *IN41 = (SENT = '1')
EVAL @T1@ = ' @IN@ '
IF SENT = '0'
EVAL @T1@ = ' @IN@ (' + %CHAR(NEWC) + ' new) '
ENDIF
EVAL @T2@ = ' Sent '
"""
# ---------------- OVMSGS / OVMAIL ----------------
BOX = """
KEY2 | KLIST
 | KFLD | | KSTMP
 | KFLD | | KTO
@KL@
EVAL LAPP = '@APP@'
@MAIN@
EVAL *INLR = *ON
* ---- newest first, one page ----
LOAD | BEGSR
EVAL @P@LNA = *BLANKS
""" + CLRIND + """
EVAL NMATCH = 0
EVAL NEWC = 0
EVAL BASE = PGNO * @N@
*HIVAL | SETGT | @REC@
 | READP(N) | @REC@
DOW NOT %EOF(@PF@)
@VISCHK@
IF @VCOND@
EVAL NMATCH = NMATCH + 1
EVAL FLAG = ' '
IF SENT = '0' AND @p@STAT = 'N'
EVAL NEWC = NEWC + 1
EVAL FLAG = '*'
ENDIF
""" + paged('@N@') + """
EVAL WHO = @p@FROM
IF SENT = '1'
EVAL WHO = @p@TO
ENDIF
 | MOVE | @p@STMP | WSTMP
EXSR FMTDT
EVAL @P@LN(ROW) = FLAG + ' ' + WHO + ' ' + WDT + '  ' + @TXT@
EVAL KS(ROW) = @p@STMP
EVAL KT(ROW) = @p@TO
IF FLAG = '*'
EVAL *IN(60 + ROW) = *ON
ENDIF
ENDIF
ENDIF
 | READP(N) | @REC@
ENDDO
""" + shown('@N@') + """
IF SENT = '1'
EVAL TTLW = '@TS@ - ' + %CHAR(NMATCH)
EVAL COLH = COLHS
ELSE
EVAL TTLW = '@TI@ - ' + %CHAR(NMATCH) + ', ' + %CHAR(NEWC) + ' new'
EVAL COLH = COLHI
ENDIF
 | ENDSR
* ---- send to a user or everyone ----
SENDTO | BEGSR
EVAL NSENT = 0
IF TOU = 'ALL'
*LOVAL | SETLL | USERREC
 | READ | USERREC
DOW NOT %EOF(OVUSERP)
IF USSTAT = 'A' AND USUSER <> PGMUSR
EVAL RCPT = USUSER
EXSR WR1
ENDIF
 | READ | USERREC
ENDDO
ELSE
TOU | CHAIN | USERREC
IF %FOUND(OVUSERP)
EVAL RCPT = TOU
EXSR WR1
ENDIF
ENDIF
IF NSENT = 0
EVAL MSG = %TRIM(TOU) + ' is not an enrolled user.  Press F4 for a list.'
ELSE
EVAL MSG = 'Sent to ' + %CHAR(NSENT) + ' recipient(s).'
""" + log('SEND', "'To ' + %TRIM(TOU) + ', ' + %CHAR(NSENT) + ' copies'") + """
ENDIF
 | ENDSR
WR1 | BEGSR
EVAL @p@TO = RCPT
EXSR NEWTS
EVAL @p@STMP = TS
 | WRITE | @REC@
EVAL NSENT = NSENT + 1
EVAL QSRC = NTFY
EXSR QUOTE
EVAL CMD = 'SNDMSG MSG(''' + QTXT + ''') TOUSR(' + %TRIM(RCPT) + ')'
EXSR RUNCMD
EVAL *IN50 = *OFF
 | ENDSR
@TAIL@
"""
BKEYS = """
IF *IN05 = *ON
ITER
ENDIF
IF *IN04 = *ON
 | CALL | 'OVFIND' | | 50
EVAL *IN50 = *OFF
ITER
ENDIF
IF *IN06 = *ON
EVAL PREFTO = *BLANKS
@CLR@
EXSR COMPOS
ITER
ENDIF
IF *IN10 = *ON
IF SENT = '1'
EVAL SENT = '0'
ELSE
EVAL SENT = '1'
ENDIF
EVAL PGNO = 0
ITER
ENDIF
@XKEYS@
"""
BACTS = """
EVAL DCNT = 0
1 | DO | NSHOW | ROW
EVAL OP = %TRIM(@P@OP(ROW))
LCASE:UCASE | XLATE | OP | OP
IF OP <> *BLANKS
EVAL KSTMP = KS(ROW)
EVAL KTO = KT(ROW)
SELECT
WHEN OP = '4'
@DEL4@
@XACT@
ENDSL
ENDIF
 | ENDDO
IF DCNT > 0
EVAL MSG = %CHAR(DCNT) + ' deleted.'
""" + log('DELETE', "%CHAR(DCNT) + ' item(s)'") + """
ENDIF
"""
COMPOS = """
DOW 1 = 1
@HDR@
 | EXFMT | @FMT@
EVAL @C@MSG = *BLANKS
IF *IN03 = *ON OR *IN12 = *ON
LEAVE
ENDIF
IF *IN04 = *ON
EXSR LOOKUP
IF SELUSR <> *BLANKS
EVAL @C@TO = SELUSR
ENDIF
ITER
ENDIF
EVAL TOU = %TRIML(@C@TO)
LCASE:UCASE | XLATE | TOU | TOU
IF TOU = *BLANKS OR @NEED@ = *BLANKS
EVAL @C@MSG = 'Both the recipient and the @WHAT@ are needed.'
ITER
ENDIF
@SET@
EXSR SENDTO
IF NSENT = 0
EVAL @C@MSG = MSG
EVAL MSG = *BLANKS
ITER
ENDIF
LEAVE
ENDDO
""" + INDOFF
NBOX = 15  # rows on the message and mail lists (rows 5 to 19)
# DEL4 is what option 4 does; the default deletes the item for both people.
# VISCHK runs before each item is listed and VISAND can then hide it.
DEL4 = "KEY2 | CHAIN | @REC@\nIF %FOUND(@PF@)\n | DELETE | @REC@\nEVAL DCNT = DCNT + 1\nENDIF\n"
def box(name, pfile, rec, p, P, fmt, hid, app, ts, ti, colhs, colhi, fk1, fk2, txt, clr, xkeys, xact, pre, extraD, tail, r0=5,
        files=(), del4=DEL4, vischk='', visand='', klist='', n=NBOX):
    # the item belongs in the folder shown; with VISAND it must also be visible
    vcond = "(SENT = '1' AND @p@FROM = PGMUSR) OR (SENT = '0' AND @p@TO = PGMUSR)"
    if visand: vcond = '(' + vcond + ')' + visand
    rp = lambda t: t.replace('@REC@', rec).replace('@PF@', pfile).replace('@p@', p).replace('@P@', P)
    main = listmain(P, fmt, hid, pre=pre, keys=BKEYS.replace('@CLR@', clr).replace('@XKEYS@', xkeys), acts=rp(BACTS.replace('@DEL4@', del4).replace('@XACT@', xact)), deflt='5', r0=r0, lcol=7, n=n)
    body = rp(BOX.replace('@MAIN@', main).replace('@TAIL@', tail).replace('@APP@', app).replace('@TS@', ts).replace('@TI@', ti).replace('@TXT@', txt)
              .replace('@VISCHK@', vischk).replace('@VCOND@', vcond).replace('@KL@', klist).replace('@N@', str(n)))
    prog(name, [(pfile, 'U'), ('OVUSERP', 'I')] + list(files), name,
      listds(P, 72, n) + [S('SENT', 1, kw="INZ('0')"), S('NEWC', 5, 0), S('FLAG', 1), S('WHO', 10), S('TOU', 10), S('PREFTO', 10), S('RCPT', 10),
        S('NSENT', 5, 0), S('KT', 10, kw='DIM(%d)' % n), S('KTO', 10), S('NTFY', 100), S('COLH', 74)] + extraD +
      DC('COLHS', colhs) + DC('COLHI', colhi) + DC('FK1', fk1) + DC('FK2', fk2), body)
s = Scr('OVMSGS'); lay_msgs(s); s.edit('MSEND', 'S')
s.inp('To user or ALL', 'STO', 10, 4, lc=False, pos=27); s.t(4, 40, 'F4 shows a list', 'COLOR(BLU)')
s.t(6, 3, 'Message'); s.f('STEXT', 72, 'B', 7, 3, 'CHECK(LC)', 'DSPATR(UL)')
s.edit('MVIEW', 'V'); s.ctr(2, 'Display Message', 'DSPATR(HI)')
for i, (lb, fn, ln) in enumerate((('From', 'VFROM', 10), ('To', 'VTO', 10), ('Sent', 'VWHEN', 16))):
    s.t(4 + i, 3, lb + ' ' + '. ' * ((14 - len(lb)) // 2) + ':'); s.f(fn, ln, 'O', 4 + i, 20, 'DSPATR(HI)')
s.t(8, 3, 'Message', 'COLOR(WHT)'); s.f('VTEXT', 72, 'O', 9, 3, 'DSPATR(HI)'); s.save()
box('OVMSGS', 'OVMSGP', 'MSGREC', 'MG', 'M', 'MLIST', 'OFCMSG', 'MESSAGES', 'Messages I have sent', 'Inbox',
 'Opt  To         Date/time         Message', 'Opt  From       Date/time         Message',
 '4=Delete  5=View  R=Reply   or put the cursor on a message and press Enter',
 'F1=Help  F3=Exit  F4=Search  F6=Send  F7/F8=Page  F9=To all  F10=Inbox/Sent', 'MGTEXT', '',
 "IF *IN09 = *ON\nEVAL PREFTO = 'ALL'\nEXSR COMPOS\nITER\nENDIF\n",
 "WHEN OP = '5'\nEXSR SHOW\nWHEN OP = 'R'\nEXSR REPLY\n", TABS.replace('@T1@', 'MTB1').replace('@T2@', 'MTB2').replace('@IN@', 'Inbox'), [], """
* ---- option 5: the message on its own screen, which marks it read ----
SHOW | BEGSR
KEY2 | CHAIN | MSGREC
IF %FOUND(OVMSGP)
 | MOVE | MGSTMP | WSTMP
EXSR FMTDT
EVAL VFROM = MGFROM
EVAL VTO = MGTO
EVAL VWHEN = WDT
EVAL VTEXT = MGTEXT
IF MGTO = PGMUSR AND MGSTAT = 'N'
EVAL MGSTAT = 'Y'
 | UPDATE | MSGREC
ELSE
 | UNLOCK | OVMSGP
ENDIF
""" + hdr('V', 'OFCDSPMSG', 'Enter or F12=Back to the list') + """
EVAL VMSG = *BLANKS
 | EXFMT | MVIEW
ENDIF
""" + INDOFF + """
 | ENDSR
REPLY | BEGSR
KEY2 | CHAIN(N) | MSGREC
IF %FOUND(OVMSGP)
EVAL PREFTO = MGFROM
EXSR COMPOS
ENDIF
 | ENDSR
COMPOS | BEGSR
EVAL STO = PREFTO
EVAL STEXT = *BLANKS
EVAL SMSG = 'Type a user or ALL, then the message.'
""" + COMPOS.replace('@HDR@', hdr('S', 'OFCSNDMSG', 'Enter=Send   F4=List users   F12=Cancel')).replace('@FMT@', 'MSEND').replace('@C@', 'S')
   .replace('@NEED@', 'STEXT').replace('@WHAT@', 'message').replace('@SET@', """
EVAL MGFROM = PGMUSR
EVAL MGSTAT = 'N'
EVAL MGTEXT = %TRIML(STEXT)
EVAL NTFY = '5250BBS message from ' + %TRIM(PGMUSR) + ': ' + MGTEXT
""") + """
 | ENDSR
""")
s = Scr('OVMAIL'); lay_mail(s); s.edit('LCOMP', 'C')
s.inp('To user or ALL', 'CTO', 10, 3, lc=False, pos=27); s.t(3, 40, 'F4 shows a list', 'COLOR(BLU)')
s.inp('Subject', 'CSUBJ', 50, 4, pos=27); s.t(6, 3, 'Text', 'COLOR(BLU)')
for i in range(1, 9): s.f('CB%d' % i, 72, 'B', 6 + i, 3, 'CHECK(LC)', 'DSPATR(UL)')
s.edit('LREAD', 'R'); s.f('RINF1', 74, 'O', 3, 3); s.f('RINF2', 74, 'O', 4, 3); s.f('RSUBJ', 74, 'O', 5, 3, 'DSPATR(HI)')
for i in range(1, 9): s.f('RB%d' % i, 72, 'O', 6 + i, 3)
s.edit('LCLEAN', 'Y'); s.t(3, 3, 'Delete your own copies of old mail.  The other person keeps theirs.', 'COLOR(BLU)')
s.inp('Delete mail before', 'YDATE', 10, 5, lc=False); s.t(5, 37, 'a date such as 1/31/2026', 'COLOR(BLU)')
s.inp('From which folder', 'YBOX', 1, 7, lc=False); s.t(7, 37, 'B = both, M = mailbox, S = sent', 'COLOR(BLU)')
s.t(9, 3, 'Unread mail in your mailbox is deleted too.', 'COLOR(RED)')
s.save()
box('OVMAIL', 'OVMAILP', 'MAILREC', 'MM', 'L', 'LLIST', 'OFCMAIL', 'MAIL', 'Mail I have sent', 'Mailbox',
 'Opt  To         Date/time         Subject', 'Opt  From       Date/time         Subject',
 '4=Delete  5=Read   or put the cursor on a memo and press Enter',
 'F1=Help F3=Exit F4=Search F6=Compose F7/F8=Page F10=Mailbox/Sent F11=Clean up', 'MMSUBJ',
 "EVAL PSUBJ = *BLANKS\nEVAL PB = *BLANKS\n", "IF *IN11 = *ON\nEXSR CLEAN\nITER\nENDIF\n", "WHEN OP = '5'\nEXSR SHOW\n", TABS.replace('@T1@', 'LTB1').replace('@T2@', 'LTB2').replace('@IN@', 'Mailbox'),
 arrds('MBA', 'MB', 72, ['MMB%d' % i for i in range(1, 9)]) + arrds('RBA', 'RB', 72, ['RB%d' % i for i in range(1, 9)]) +
 arrds('CBA', 'CB', 72, ['CB%d' % i for i in range(1, 9)]) + [S('PB', 72, kw='DIM(8)'), S('PSUBJ', 50), S('WFROM', 10), S('WSUBJ', 50),
  S('KDSTMP', 'Z'), S('KDTO', 10), S('KDWHO', 1), S('MYSIDE', 1), S('OTHSDE', 1), S('VIS', 1), S('GONE', 1), S('SAVSNT', 1)], """
SHOW | BEGSR
KEY2 | CHAIN | MAILREC
IF %FOUND(OVMAILP)
IF MMTO = PGMUSR AND MMSTAT = 'N'
EVAL MMSTAT = 'Y'
 | UPDATE | MAILREC
ELSE
 | UNLOCK | OVMAILP
ENDIF
 | MOVE | MMSTMP | WSTMP
EXSR FMTDT
EVAL RINF1 = 'From: ' + %TRIMR(MMFROM) + '    To: ' + MMTO
EVAL RINF2 = 'Date: ' + WDT
EVAL RSUBJ = 'Subject: ' + MMSUBJ
EVAL RB = MB
EVAL RMSG = *BLANKS
EVAL WFROM = MMFROM
EVAL WSUBJ = MMSUBJ
DOW 1 = 1
""" + hdr('R', 'OFCMAILRD', 'F6=Reply   F9=Forward   F10=Print   F12=Back') + """
 | EXFMT | LREAD
EVAL RMSG = *BLANKS
SELECT
WHEN *IN06 = *ON
EVAL PREFTO = WFROM
EVAL PSUBJ = 'Re: ' + WSUBJ
EVAL PB = *BLANKS
EXSR COMPOS
LEAVE
WHEN *IN09 = *ON
EVAL PREFTO = *BLANKS
EVAL PSUBJ = 'Fw: ' + WSUBJ
EVAL PB = RB
EXSR COMPOS
LEAVE
WHEN *IN10 = *ON
""" + popen("'Mail memo'") + pl('RINF1') + pl('RINF2') + pl('RSUBJ') + pl('*BLANKS') + """
1 | DO | 8 | J
""" + pl('RB(J)') + """
 | ENDDO
""" + PCLOSE + """
EVAL RMSG = MSG
EVAL MSG = *BLANKS
OTHER
LEAVE
ENDSL
ENDDO
ENDIF
""" + INDOFF + """
 | ENDSR
COMPOS | BEGSR
EVAL CTO = PREFTO
EVAL CSUBJ = PSUBJ
EVAL CB = PB
EVAL CMSG = 'Fill in the memo, then press Enter to send.'
""" + COMPOS.replace('@HDR@', hdr('C', 'OFCMAILNEW', 'Enter=Send   F4=List users   F12=Cancel')).replace('@FMT@', 'LCOMP').replace('@C@', 'C')
   .replace('@NEED@', 'CSUBJ').replace('@WHAT@', 'subject').replace('@SET@', """
EVAL MMFROM = PGMUSR
EVAL MMSTAT = 'N'
EVAL MMSUBJ = %TRIML(CSUBJ)
EVAL MB = CB
EVAL NTFY = 'You have 5250BBS mail from ' + %TRIM(PGMUSR) + ': ' + MMSUBJ
""") + """
 | ENDSR
* ---- VIS = 0 when the memo in MAILREC was deleted from this folder ----
VISCHK | BEGSR
EVAL VIS = '1'
EVAL KDSTMP = MMSTMP
EVAL KDTO = MMTO
EVAL KDWHO = 'R'
IF SENT = '1'
EVAL KDWHO = 'S'
ENDIF
KEY3D | CHAIN(N) | MDELREC
IF %FOUND(OVMDELP)
EVAL VIS = '0'
ENDIF
 | ENDSR
* ---- delete my copy of memo KSTMP/KTO from the folder SENT says ----
* If the other person already deleted theirs, the memo goes for good,
* with both marks.  Otherwise only a mark is written, and the memo stays
* for them.  GONE = 1 when the memo itself was deleted.
DELMINE | BEGSR
EVAL GONE = '0'
EVAL MYSIDE = 'R'
EVAL OTHSDE = 'S'
IF SENT = '1'
EVAL MYSIDE = 'S'
EVAL OTHSDE = 'R'
ENDIF
KEY2 | CHAIN | MAILREC
IF %FOUND(OVMAILP)
EVAL KDSTMP = KSTMP
EVAL KDTO = KTO
EVAL KDWHO = OTHSDE
KEY3D | CHAIN(N) | MDELREC
IF %FOUND(OVMDELP)
 | DELETE | MAILREC
EVAL GONE = '1'
KEY2D | SETLL | MDELREC
KEY2D | READE | MDELREC
DOW NOT %EOF(OVMDELP)
 | DELETE | MDELREC
KEY2D | READE | MDELREC
ENDDO
ELSE
* the mark is written while the memo is still locked, so if both people
* delete at the same moment the second one is sure to see the first mark
EVAL DXSTMP = KSTMP
EVAL DXTO = KTO
EVAL DXWHO = MYSIDE
 | TIME | | DXWHEN
* a mark that is already there (WRITE fails on the UNIQUE key) is fine
 | WRITE | MDELREC | | 50
EVAL *IN50 = *OFF
* a memo the recipient threw away no longer counts as new mail
IF MYSIDE = 'R' AND MMSTAT = 'N'
EVAL MMSTAT = 'Y'
 | UPDATE | MAILREC
ELSE
 | UNLOCK | OVMAILP
ENDIF
ENDIF
EVAL DCNT = DCNT + 1
ENDIF
 | ENDSR
* ---- F11: delete my copies of mail older than a date ----
CLEAN | BEGSR
EVAL YDATE = *BLANKS
EVAL YBOX = 'B'
EVAL YMSG = 'Mail from before this day is deleted from your folders.'
DOW 1 = 1
""" + hdr('Y', 'BBSMAILCLN', 'Enter=Delete   F12=Cancel') + """
 | EXFMT | LCLEAN
EVAL YMSG = *BLANKS
IF *IN03 = *ON OR *IN12 = *ON
LEAVE
ENDIF
EVAL DUE = YDATE
EXSR PARSED
IF NERR = '1' OR DUEVAL = 0
EVAL YMSG = 'Type the date as month/day/year, such as 1/31/2026.'
ITER
ENDIF
IF YBOX <> 'B' AND YBOX <> 'M' AND YBOX <> 'S'
EVAL YMSG = 'Folder must be B (both), M (mailbox) or S (sent).'
ITER
ENDIF
EVAL SAVSNT = SENT
EVAL DCNT = 0
*LOVAL | SETLL | MAILREC
 | READ(N) | MAILREC
DOW NOT %EOF(OVMAILP)
* the day the memo was sent, as YYYYMMDD
 | MOVE | MMSTMP | WSTMP
EVAL W8 = %SUBST(WSTMP:1:4) + %SUBST(WSTMP:6:2) + %SUBST(WSTMP:9:2)
 | MOVE | W8 | N8
IF N8 < DUEVAL
EVAL KSTMP = MMSTMP
EVAL KTO = MMTO
EVAL GONE = '0'
* my copy in my mailbox
IF MMTO = PGMUSR AND YBOX <> 'S'
EVAL SENT = '0'
EXSR VISCHK
IF VIS = '1'
EXSR DELMINE
ENDIF
ENDIF
* my copy in my sent mail, unless the memo is gone already
IF GONE = '0' AND MMFROM = PGMUSR AND YBOX <> 'M'
EVAL SENT = '1'
EXSR VISCHK
IF VIS = '1'
EXSR DELMINE
ENDIF
ENDIF
ENDIF
 | READ(N) | MAILREC
ENDDO
EVAL SENT = SAVSNT
EVAL PGNO = 0
EVAL MSG = %CHAR(DCNT) + ' memo(s) deleted from your folders.'
""" + log('MAILCLEAN', "%CHAR(DCNT) + ' memo(s) before ' + YDATE") + """
LEAVE
ENDDO
""" + INDOFF + """
 | ENDSR
""", files=[('OVMDELP', 'U')], del4="EXSR DELMINE\n", vischk="EXSR VISCHK\n", visand=" AND VIS = '1'",
 klist="KEY2D | KLIST\n | KFLD | | KDSTMP\n | KFLD | | KDTO\nKEY3D | KLIST\n | KFLD | | KDSTMP\n | KFLD | | KDTO\n | KFLD | | KDWHO\n")
