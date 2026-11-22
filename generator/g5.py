# ---------------- OVFIND: search the conference posts ----------------
# Only the posts are searched.  Each post is listed once, with the first of
# its lines that matches, and 5 (or the cursor) opens the topic in OVPOST at
# that post.  Fifteen results to a page, so no row of the screen is idle.
NFIND = 15
s = Scr('OVFIND'); s.rec('FLIST'); s.f('FHDR', 78, 'O', 1, 2, 'DSPATR(HI)'); s.ctr(2, 'S E A R C H   P O S T S', 'DSPATR(HI)')
s.t(3, 3, 'Look for . . .'); s.f('FFND', 30, 'B', 3, 19, 'CHECK(LC)', 'DSPATR(UL)', 'DSPATR(PC)')
s.t(3, 52, 'in every conference', 'COLOR(BLU)')
s.f('FTTL', 50, 'O', 4, 3, 'DSPATR(HI)'); s.f('FCOL', 74, 'O', 5, 3, 'COLOR(BLU)')
for i in range(1, NFIND + 1): s.f('FOP%02d' % i, 2, 'I', 5 + i, 3, 'CHECK(LC)', 'DSPATR(UL)'); s.f('FLN%02d' % i, 72, 'O', 5 + i, 7)
s.f('FMSG', 74, 'O', 21, 3, 'DSPATR(HI)'); s.f('FFK1', 78, 'O', 22, 2, 'COLOR(BLU)'); s.f('FFK2', 78, 'O', 23, 2, 'COLOR(BLU)')
s.save()
prog('OVFIND', [('OVPSTLP', 'I'), ('OVCONFP', 'I'), ('OVTOPP', 'I')], 'OVFIND', listds('F', 72, NFIND) +
 [S('ULINE', 76), S('KC', 5, 0, 'DIM(%d)' % NFIND), S('KT', 5, 0, 'DIM(%d)' % NFIND), S('KP', 5, 0, 'DIM(%d)' % NFIND),
  S('LCONF', 5, 0), S('LTOP', 5, 0), S('LPOST', 5, 0), S('WMODE', 1), S('WCONF', 5, 0), S('WTOP', 5, 0), S('WPOST', 5, 0),
  S('WCNF', 30), S('WSUBJ', 50)] +
 DC('COLH', 'Opt  Conference > topic  #post: the line that matches') +
 DC('FK1', fit('5=Read the topic at that post   or put the cursor on a result and press Enter')) +
 DC('FK2', fit('F1=Help  F3=Exit  F7/F8=Page')), """
KEYT | KLIST
 | KFLD | | PLCONF
 | KFLD | | PLTOP
EVAL LAPP = 'SEARCH'
""" + listmain('F', 'FLIST', 'BBSFIND', find=True, deflt='5', r0=6, lcol=7, n=NFIND, acts="""
* open the first result that has a 5 beside it
1 | DO | NSHOW | ROW
IF %TRIM(FOP(ROW)) = '5'
EVAL WMODE = 'R'
EVAL WCONF = KC(ROW)
EVAL WTOP = KT(ROW)
EVAL WPOST = KP(ROW)
 | CALL | 'OVPOST' | | 50
 | PARM | | WMODE
 | PARM | | WCONF
 | PARM | | WTOP
 | PARM | | WPOST
IF *IN50 = *ON
EVAL MSG = 'Program OVPOST could not be run.'
EVAL *IN50 = *OFF
ENDIF
LEAVE
ENDIF
 | ENDDO
""") + """
EVAL *INLR = *ON
* ---- one page of matching posts ----
* The post lines come in key order (conference, topic, post, line), so the
* lines of one post are together: once a post has matched, its other
* lines are skipped.
LOAD | BEGSR
EVAL FLNA = *BLANKS
EVAL NMATCH = 0
EVAL BASE = PGNO * """ + str(NFIND) + """
EVAL TTLW = 'Type a word or part of one, and press Enter.'
IF UNEED <> *BLANKS
EVAL LCONF = 0
EVAL LTOP = 0
EVAL LPOST = 0
*LOVAL | SETLL | PSTLREC
 | READ | PSTLREC
DOW NOT %EOF(OVPSTLP)
IF PLCONF <> LCONF OR PLTOP <> LTOP OR PLPOST <> LPOST
EVAL ULINE = PLTEXT
LCASE:UCASE | XLATE | ULINE | ULINE
IF %SCAN(%TRIMR(UNEED):ULINE) > 0
EVAL LCONF = PLCONF
EVAL LTOP = PLTOP
EVAL LPOST = PLPOST
EVAL NMATCH = NMATCH + 1
""" + paged(NFIND) + """
EXSR NAMES
EVAL FLN(ROW) = %TRIMR(%SUBST(WCNF:1:16)) + ' > ' + %TRIMR(%SUBST(WSUBJ:1:24)) + ' #' + %CHAR(PLPOST) + ': ' + %TRIM(PLTEXT)
EVAL KC(ROW) = PLCONF
EVAL KT(ROW) = PLTOP
EVAL KP(ROW) = PLPOST
ENDIF
ENDIF
ENDIF
 | READ | PSTLREC
ENDDO
EVAL TTLW = %CHAR(NMATCH) + ' post(s) found'
ENDIF
""" + shown(NFIND) + """
 | ENDSR
* ---- the names of the conference and topic of the current post line ----
NAMES | BEGSR
EVAL WCNF = '?'
EVAL WSUBJ = '?'
PLCONF | CHAIN | CONFREC
IF %FOUND(OVCONFP)
EVAL WCNF = CFNAME
ENDIF
KEYT | CHAIN | TOPREC
IF %FOUND(OVTOPP)
EVAL WSUBJ = TPSUBJ
ENDIF
 | ENDSR
""")
# ---------------- OVCHAT: the group chat ----------------
# One room (key EVERYONE) for all users, refreshing by itself every two
# seconds while the user types.  How the typing survives the refresh:
#  - The whole screen is one record, CHATSCR, always written with INVITE,
#    OVERLAY and PUTOVR.  Once it is on the screen, PUTOVR sends only the
#    fields that have OVRDTA: the history, the Online line and the last line.
#  - The Say field has OVRDTA only under indicator 48.  48 is on just for the
#    write after a line was sent, which empties the field; on every timer
#    refresh it is off, so what the user is typing is never sent over.
#  - The file is created with WAITRCD(2): READ waits two seconds for a key
#    and then ends with status 01331, and the loop refreshes.
#  - WRITE(E): if a key arrived just as the refresh was being written, the
#    write fails; that input is read and handled first, so nothing is lost.
# F7 scrolls up through the history and F8 down; while scrolled back the
# history holds still (KEEP) and only the Online line refreshes.
# CHATAUTO: with True the history also follows new lines on every timed
# refresh.  For now it is False: the history is read again only when the
# user presses a key (Enter, F5, F7, F8).  The two-second timer still runs,
# so the user stays on the Online line and that line stays current.
CHATAUTO = False
NCH = 19
s = Scr('OVCHAT'); s.rec('BLANK'); s.t(1, 2, ' ')
s.rec('CHATSCR', 'INVITE', 'OVERLAY', 'PUTOVR')
s.f('CHHDR', 78, 'O', 1, 2, 'DSPATR(HI)')
s.f('CHWHO', 76, 'O', 2, 3, 'OVRDTA', 'COLOR(TRQ)')
for i in range(1, NCH + 1): s.f('CH%02d' % i, 76, 'O', 2 + i, 3, 'OVRDTA')
s.t(NCH + 3, 3, 'Say . . .'); s.f('CHSAY', 60, 'B', NCH + 3, 14, 'CHECK(LC)', 'DSPATR(UL)', (' 48', 'OVRDTA'))
s.f('CHFK', 78, 'O', NCH + 4, 2, 'OVRDTA', 'COLOR(BLU)'); s.save()
prog('OVCHAT', [('OVCHATP', 'U'), ('OVONLP', 'U')], 'OVCHAT', arrds('CHLA', 'CHL', 76, ['CH%02d' % i for i in range(1, NCH + 1)]) +
 [S('KROOM', 20), S('OFFS', 7, 0), S('SKIP', 7, 0), S('MORE', 1), S('NHERE', 5, 0), S('WHOL', 68),
  S('CUTOFF', 'Z'), S('SHOWM', 74), S('KEEP', 1, kw="INZ('0')"), S('DONE', 1, kw="INZ('0')"), S('CLEAR', 1, kw="INZ('0')")] +
 DC('KEYS', fit('F1=Help  Enter=Send  F7=Older  F8=Newer  F5=Newest  F3=Exit')), """
EVAL LAPP = 'CHAT'
EVAL KROOM = 'EVERYONE'
EVAL OFFS = 0
EVAL HDRID = 'BBSCHAT'
EXSR HDR
EVAL CHHDR = HDRLN
* clear what the menu left on the screen; from here on only CHATSCR
 | WRITE | BLANK
DOW DONE = '0'
EXSR HERE
IF KEEP = '0'
EXSR LOADC
ENDIF
EVAL KEEP = '0'
EXSR STATLN
* 48 on only right after a line was sent: the Say field is emptied
IF CLEAR = '1'
EVAL CHSAY = *BLANKS
EVAL *IN48 = *ON
ELSE
EVAL *IN48 = *OFF
ENDIF
 | WRITE(E) | CHATSCR
EVAL *IN48 = *OFF
EVAL CLEAR = '0'
IF %ERROR
* a key arrived between the timed READ and this WRITE: read it first
 | READ(E) | OVCHAT
IF NOT %ERROR
EXSR INPUT
ELSE
IF %STATUS(OVCHAT) <> 1331
EVAL DONE = '1'
ENDIF
ENDIF
ITER
ENDIF
* wait up to two seconds for a key
 | READ(E) | OVCHAT
IF %ERROR
IF %STATUS(OVCHAT) = 1331
* time is up: refresh""" + ("""; while scrolled back the history holds still
IF OFFS > 0
EVAL KEEP = '1'
ENDIF
""" if CHATAUTO else """ the Online line; the history waits for a key
EVAL KEEP = '1'
""") + """
ELSE
EVAL DONE = '1'
ENDIF
ELSE
EXSR INPUT
ENDIF
ENDDO
KUSER | CHAIN | ONLREC
IF %FOUND(OVONLP)
 | DELETE | ONLREC
ENDIF
EVAL *INLR = *ON
* ---- a key was pressed ----
INPUT | BEGSR
EVAL SHOWM = *BLANKS
SELECT
WHEN *IN03 = *ON OR *IN12 = *ON
EVAL DONE = '1'
* F8: down, towards the newest lines
WHEN *IN08 = *ON
EVAL OFFS = OFFS - @NCH@
IF OFFS <= 0
EVAL OFFS = 0
EVAL SHOWM = 'These are the newest lines.'
ENDIF
* F7: up, towards older lines, while there are any
WHEN *IN07 = *ON
IF MORE = '1'
EVAL OFFS = OFFS + @NCH@
ELSE
EVAL SHOWM = 'This is the start of the chat.'
ENDIF
WHEN *IN05 = *ON
EVAL OFFS = 0
OTHER
* Enter: send the line, then empty the Say field on the next write
IF CHSAY <> *BLANKS
EVAL CHROOM = KROOM
EXSR NEWTS
EVAL CHSTMP = TS
EVAL CHFROM = PGMUSR
EVAL CHTEXT = %TRIML(CHSAY)
 | WRITE | CHATREC
EVAL OFFS = 0
ENDIF
EVAL CLEAR = '1'
ENDSL
 | ENDSR
* ---- stamp this user as here, and list who is ----
HERE | BEGSR
KUSER | CHAIN | ONLREC
EVAL ONUSER = KUSER
 | TIME | | ONSTMP
IF %FOUND(OVONLP)
 | UPDATE | ONLREC
ELSE
 | WRITE | ONLREC | | 50
EVAL *IN50 = *OFF
ENDIF
 | TIME | | CUTOFF
 | SUBDUR | 30:*S | CUTOFF
EVAL NHERE = 0
EVAL WHOL = *BLANKS
*LOVAL | SETLL | ONLREC
 | READ(N) | ONLREC
DOW NOT %EOF(OVONLP)
IF ONSTMP >= CUTOFF
EVAL NHERE = NHERE + 1
* user IDs separated by commas; names that no longer fit are cut off
IF WHOL = *BLANKS
EVAL WHOL = ONUSER
ELSE
EVAL WHOL = %TRIMR(WHOL) + ',' + ONUSER
ENDIF
ENDIF
 | READ(N) | ONLREC
ENDDO
EVAL CHWHO = 'Online: ' + WHOL
 | ENDSR
* ---- @NCH@ lines, OFFS lines back from the newest ----
* The room is read backwards from its end: skip OFFS lines, then fill the
* screen from the bottom up.  MORE = 1 when older lines are left over.
* Only lines written by people count.  Older versions also stored
* 'joined' and 'left' lines (CHFROM = *); they are passed over.
LOADC | BEGSR
EVAL CHLA = *BLANKS
EVAL MORE = '0'
EVAL SKIP = OFFS
EVAL ROW = @NCH@
KROOM | SETGT | CHATREC
KROOM | READPE(N) | CHATREC
DOW NOT %EOF(OVCHATP) AND SKIP > 0
IF CHFROM <> '*'
EVAL SKIP = SKIP - 1
ENDIF
KROOM | READPE(N) | CHATREC
ENDDO
DOW NOT %EOF(OVCHATP) AND ROW >= 1
IF CHFROM <> '*'
 | MOVE | CHSTMP | WSTMP
EVAL CHL(ROW) = %SUBST(WSTMP:12:2) + ':' + %SUBST(WSTMP:15:2) + ' ' + %TRIMR(CHFROM) + ': ' + CHTEXT
EVAL ROW = ROW - 1
ENDIF
KROOM | READPE(N) | CHATREC
ENDDO
* MORE = 1 when an older line written by someone is left
DOW NOT %EOF(OVCHATP) AND CHFROM = '*'
KROOM | READPE(N) | CHATREC
ENDDO
IF NOT %EOF(OVCHATP)
EVAL MORE = '1'
ENDIF
 | ENDSR
* ---- the last line: a message until the next key, else the keys ----
STATLN | BEGSR
EVAL CHFK = KEYS
IF SHOWM <> *BLANKS
EVAL CHFK = SHOWM
ENDIF
 | ENDSR
""".replace('@NCH@', str(NCH)), dspkw='MAXDEV(*FILE)')
