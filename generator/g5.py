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
# One room (key EVERYONE) for all users.  The newest NCH lines refresh
# by themselves every two seconds.  F7 steps up (back) through the history
# NCH lines at a time and F8 down (forward) again.  While scrolled back
# (OFFS > 0) the two-second time-out still keeps this user in the 'here
# now' list, but the history lines are not reloaded (KEEP), so they hold
# still.
# Each refresh stamps the user in OVONLP, and line 2 lists everybody
# stamped in the last 30 seconds.
# Layout: header, who is online, NCH lines of chat, the line to type in,
# and the function keys.  A short message such as 'This is the start of the
# chat' shows in place of the function keys until the next key is pressed.
# No row is left empty.
NCH = 19
s = Scr('OVCHAT'); s.rec('BLANK'); s.t(1, 2, ' ')
# The 5250 only sends what was typed when Enter or a function key is
# pressed, so the timed refresh cannot read the Say line.  The Say line is
# therefore a record of its own, SAYREC, written only on a full redraw; the
# refresh rewrites CHATSCR alone, which has no input fields, and so never
# touches what the user is typing.
#   indicator 45: INVITE on SAYREC   (full redraw)
#   indicator 47: INVITE on CHATSCR  (two-second refresh)
#   indicator 46: PUTOVR on CHATSCR  (refresh sends only the OVRDTA fields)
s.rec('CHATSCR', 'OVERLAY'); s.reck('INVITE', ' 47'); s.reck('PUTOVR', ' 46')
s.f('CHHDR', 78, 'O', 1, 2, 'DSPATR(HI)')
s.f('CHWHO', 76, 'O', 2, 3, 'OVRDTA', 'COLOR(TRQ)')
for i in range(1, NCH + 1): s.f('CH%02d' % i, 76, 'O', 2 + i, 3, 'OVRDTA')
s.f('CHFK', 78, 'O', NCH + 4, 2, 'OVRDTA', 'COLOR(BLU)')
s.rec('SAYREC', 'OVERLAY'); s.reck('INVITE', ' 45')
s.t(NCH + 3, 3, 'Say . . .'); s.f('CHSAY', 60, 'B', NCH + 3, 14, 'CHECK(LC)', 'DSPATR(UL)'); s.save()
prog('OVCHAT', [('OVCHATP', 'U'), ('OVONLP', 'U')], 'OVCHAT', arrds('CHLA', 'CHL', 76, ['CH%02d' % i for i in range(1, NCH + 1)]) +
 [S('KROOM', 20), S('AUTO', 1), S('FULL', 1), S('OFFS', 7, 0), S('SKIP', 7, 0), S('MORE', 1), S('NHERE', 5, 0), S('WHOL', 68),
  S('CUTOFF', 'Z'), S('SAYS', 60), S('SHOWM', 74), S('KEEP', 1, kw="INZ('0')")] +
 DC('KEYS', fit('F1=Help  Enter=Send  F7=Older  F8=Newer  F5=Newest  F3=Exit')), """
EVAL LAPP = 'CHAT'
EVAL KROOM = 'EVERYONE'
EVAL OFFS = 0
EVAL AUTO = '1'
EVAL FULL = '1'
EVAL SAYS = %TRIM(PGMUSR) + ' joined the chat.'
EXSR SYSLN
DOW 1 = 1
EXSR HERE
IF KEEP = '0'
EXSR LOADC
ENDIF
EVAL KEEP = '0'
IF FULL = '1'
EVAL HDRID = 'BBSCHAT'
EXSR HDR
EVAL CHHDR = HDRLN
* a message stays on the function key line until the next key is pressed
EVAL SHOWM = MSG
EVAL MSG = *BLANKS
EXSR STATLN
ENDIF
IF AUTO = '1'
* read with a two second time-out, so new lines appear while the
* keyboard stays open.  A full redraw writes everything and invites input
* through SAYREC; a refresh rewrites only the chat area (CHATSCR, with
* PUTOVR) and invites input through it, leaving the Say line alone.
IF FULL = '1'
EVAL *IN45 = *ON
EVAL *IN46 = *OFF
EVAL *IN47 = *OFF
 | WRITE | BLANK
 | WRITE | CHATSCR
 | WRITE | SAYREC
ELSE
EVAL *IN45 = *OFF
EVAL *IN46 = *ON
EVAL *IN47 = *ON
 | WRITE | CHATSCR
ENDIF
* CHATSCR has no input fields, so what is read is SAYREC: the Say line
 | READ | OVCHAT | | 5152
IF *IN51 = *ON
IF DSPSTS = 1331
EVAL FULL = '0'
* reading history: refresh who is here, but leave the lines alone
IF OFFS > 0
EVAL KEEP = '1'
ENDIF
ELSE
EVAL AUTO = '0'
EVAL FULL = '1'
EVAL MSG = 'This display cannot refresh by itself.  Press F5 to see new lines.'
ENDIF
EVAL *IN51 = *OFF
ITER
ENDIF
ELSE
EVAL *IN45 = *OFF
EVAL *IN46 = *OFF
EVAL *IN47 = *OFF
 | WRITE | BLANK
 | WRITE | CHATSCR
 | EXFMT | SAYREC
ENDIF
EVAL FULL = '1'
EVAL SHOWM = *BLANKS
IF *IN03 = *ON OR *IN12 = *ON
LEAVE
ENDIF
* F8: down, towards the newest lines
IF *IN08 = *ON
EVAL OFFS = OFFS - @NCH@
IF OFFS <= 0
EVAL OFFS = 0
EVAL MSG = 'These are the newest lines.'
ENDIF
ITER
ENDIF
* F7: up, towards older lines, while there are any
IF *IN07 = *ON
IF MORE = '1'
EVAL OFFS = OFFS + @NCH@
ELSE
EVAL MSG = 'This is the start of the chat.'
ENDIF
ITER
ENDIF
IF *IN05 = *ON
EVAL OFFS = 0
ITER
ENDIF
IF CHSAY <> *BLANKS
EVAL CHROOM = KROOM
EXSR NEWTS
EVAL CHSTMP = TS
EVAL CHFROM = PGMUSR
EVAL CHTEXT = %TRIML(CHSAY)
 | WRITE | CHATREC
EVAL CHSAY = *BLANKS
EVAL OFFS = 0
ENDIF
ENDDO
EVAL SAYS = %TRIM(PGMUSR) + ' left the chat.'
EXSR SYSLN
KUSER | CHAIN | ONLREC
IF %FOUND(OVONLP)
 | DELETE | ONLREC
ENDIF
EVAL *INLR = *ON
* ---- a line from the board itself, such as who joined: CHFROM is * ----
SYSLN | BEGSR
EVAL CHROOM = KROOM
EXSR NEWTS
EVAL CHSTMP = TS
EVAL CHFROM = '*'
EVAL CHTEXT = SAYS
 | WRITE | CHATREC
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
LOADC | BEGSR
EVAL CHLA = *BLANKS
EVAL MORE = '0'
EVAL SKIP = OFFS
EVAL ROW = @NCH@
KROOM | SETGT | CHATREC
KROOM | READPE(N) | CHATREC
DOW NOT %EOF(OVCHATP) AND SKIP > 0
EVAL SKIP = SKIP - 1
KROOM | READPE(N) | CHATREC
ENDDO
DOW NOT %EOF(OVCHATP) AND ROW >= 1
 | MOVE | CHSTMP | WSTMP
IF CHFROM = '*'
EVAL CHL(ROW) = %SUBST(WSTMP:12:2) + ':' + %SUBST(WSTMP:15:2) + ' *** ' + CHTEXT
ELSE
EVAL CHL(ROW) = %SUBST(WSTMP:12:2) + ':' + %SUBST(WSTMP:15:2) + ' ' + %TRIMR(CHFROM) + ': ' + CHTEXT
ENDIF
EVAL ROW = ROW - 1
KROOM | READPE(N) | CHATREC
ENDDO
IF NOT %EOF(OVCHATP)
EVAL MORE = '1'
ENDIF
EXSR STATLN
 | ENDSR
* ---- the last line: a waiting message, else the function keys ----
STATLN | BEGSR
EVAL CHFK = KEYS
IF SHOWM <> *BLANKS
EVAL CHFK = SHOWM
ENDIF
 | ENDSR
""".replace('@NCH@', str(NCH)), dspkw='MAXDEV(*FILE)')
