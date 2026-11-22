# ---------------- the bulletin board: conferences, topics and posts ----------------
# OVCONF  lists the conferences; administrators add, change and delete them.
# OVTOPC  lists the topics of one conference (parameter: conference number).
# OVPOST  reads a topic post by post, and holds the post editor
#         (parameters: mode N = new topic or R = read, conference, topic).
# A topic is written only after its opening post has been saved, and the
# editor refuses an empty post, so every topic has at least one post.
def fit(text, width=78):
    # function key lines and messages must stay inside column 79
    assert len(text) <= width, (len(text), text)
    return text
DELKEY = lambda key, rec, pfn: "%s | SETLL | %s\n%s | READE | %s\nDOW NOT %%EOF(%s)\n | DELETE | %s\n%s | READE | %s\nENDDO\n" % (
    key, rec, key, rec, pfn, rec, key, rec)
ADMIN = """
EVAL ISADM = 'N'
PGMUSR | CHAIN | USERREC
IF %FOUND(OVUSERP)
EVAL ISADM = USADM
ENDIF
"""
BBSF = [('OVCONFP', 'U'), ('OVTOPP', 'U'), ('OVPOSTP', 'U'), ('OVPSTLP', 'U'), ('OVVOTEP', 'U'), ('OVKGIVP', 'U')]
def delkg(cond):
    # OVKGIVP (who gave karma for which post) is keyed by the giver first, so
    # the records of a deleted topic or conference are found by reading it
    # all.  Topic numbers can be used again, so leftovers would wrongly say
    # 'You already gave a karma point' on posts of a new topic.
    return ("*LOVAL | SETLL | KGIVREC\n | READ | KGIVREC\nDOW NOT %EOF(OVKGIVP)\nIF " + cond +
            "\n | DELETE | KGIVREC\nELSE\n | UNLOCK | OVKGIVP\nENDIF\n | READ | KGIVREC\nENDDO\n")
# ---- help ----
H('CFLIST', 'Conferences', 'Each conference is a place to talk about one subject.  It holds topics,',
  'and each topic holds the posts people write about it.', '',
  'Type 5 beside a conference, or put the cursor on it, and press Enter to',
  'see its topics.', '',
  'Administrators can also add a conference with F6, change its name or',
  'description with 2 and delete it with 4.  Deleting a conference deletes',
  'all of its topics and posts.', '',
  'The list shows how many topics each conference has and the date of its',
  'latest post.', PG)
H('CFEDIT', 'Conference', 'Give the conference a short name and a line about what belongs in it.',
  'Everyone can read it, start topics and post replies.', '', 'Press Enter to save, or F12 to leave without saving.')
H('CFDEL', 'Delete a conference', 'Type YES and press Enter to delete the conference with every topic and',
  'post in it.  This cannot be undone.  F12 keeps it.')
H('TPLIST', 'Topics', 'The topics of this conference, the newest first.', '',
  'Type 5 beside a topic, or put the cursor on it, and press Enter to read it.',
  'F6 starts a new topic: you give it a subject and write the opening post.', '',
  '4 deletes a topic.  You can delete a topic you started until somebody',
  'replies to it.  Administrators can delete any topic.', '',
  'Posts counts every post in the topic, the opening post included.', PG)
H('TPNEW', 'New topic', 'Type the subject of the topic and press Enter.  The editor opens for the',
  'opening post.  The topic is created when you post it with F10.')
H('PSEDIT', 'Post editor', 'Type your post straight into the lines.  A post has up to 200 lines.', '',
  'Roll Up and Roll Down (or F8 and F7) page through the post, 17 lines at',
  'a time.  F6 inserts an empty line where the cursor is, and F9 deletes',
  'the line the cursor is on.', '',
  'F10 posts it.  An empty post cannot be posted.', '',
  'F3 or F12 leaves.  If you have typed something you are warned first, and',
  'pressing the key again throws the text away.')
H('PSREAD', 'Reading a topic', 'The topic reads as one text: every post starts with a bright line',
  'giving its number, FIRST POST or LAST POST, the author and their karma,',
  'the date, and its likes and dislikes.', '',
  'Line 3 says MORE BELOW while there is more.  Enter, F8 or Roll Up reads',
  'on; F7 or Roll Down goes back.  F6 writes a reply to the topic.', '',
  'Put the cursor anywhere on a post, then: F9 changes it (your own posts;',
  'administrators any post), F10 likes it and F11 dislikes it (the same key',
  'again takes the vote back; never your own posts), and F4 gives its',
  'author a karma point, once for each post.', '',
  'Without the cursor on a post, the keys act on the first post shown.')
# ---------------- OVCONF ----------------
CCOLH = 'Opt ' + 'Conference'.ljust(25) + 'About'.ljust(30) + 'Topic' + ' ' + 'Last post'
s = Scr('OVCONF')
NLST = 15  # rows on the conference and topic lists
s.lst2('CFLIST', 'C', list(range(5, 5 + NLST)), 7, 72, ttl=(3, 3, 50), col=(4, 3, 74))
s.ctr(2, 'C O N F E R E N C E S', 'DSPATR(HI)')
s.f('CINF', 74, 'O', 20, 3, 'COLOR(BLU)')
s.edit('CFEDIT', 'E'); s.t(3, 3, 'A conference holds topics on one subject.', 'COLOR(BLU)')
s.inp('Name', 'ENAME', 30, 5)
s.t(7, 3, 'What it is about'); s.f('EDESC', 60, 'B', 8, 3, 'CHECK(LC)', 'DSPATR(UL)')
s.edit('CFDEL', 'X'); s.t(3, 3, 'Delete this conference with all of its topics and posts?', 'COLOR(RED)')
s.f('XNAME', 30, 'O', 5, 3, 'DSPATR(HI)')
s.inp('Type YES to delete', 'XYES', 3, 7, lc=False); s.save()
prog('OVCONF', BBSF + [('OVUSERP', 'I')], 'OVCONF', listds('C', 72, NLST) +
 [S('KC', 5, 0, 'DIM(%d)' % NLST), S('KCONF', 5, 0), S('NEWID', 5, 0), S('TRIES', 5, 0), S('W5', 5), S('ISADM', 1), S('FK1', 78), S('FK2', 78)] +
 DC('COLH', CCOLH), """
EVAL LAPP = 'CONFER'
""" + ADMIN + """
EVAL FK1 = '""" + fit('5=Open   or put the cursor on a conference and press Enter') + """'
EVAL FK2 = '""" + fit('F1=Help  F3=Exit  F5=Refresh  F7/F8=Page') + """'
EVAL CINF = '""" + fit('Pick a conference to read its topics and join in.', 74) + """'
IF ISADM = 'Y'
EVAL FK1 = '""" + fit('2=Change  4=Delete  5=Open   or the cursor on a conference and Enter') + """'
EVAL FK2 = '""" + fit('F1=Help  F3=Exit  F5=Refresh  F6=Add a conference  F7/F8=Page') + """'
EVAL CINF = '""" + fit('As an administrator you can add, change and delete conferences.', 74) + """'
ENDIF
""" + listmain('C', 'CFLIST', 'BBSCONF', deflt='5', r0=5, lcol=7, n=NLST, keys="""
IF *IN05 = *ON
ITER
ENDIF
IF *IN06 = *ON
IF ISADM = 'Y'
EXSR ADDCNF
ELSE
EVAL MSG = 'Only administrators can add conferences.'
ENDIF
ITER
ENDIF
""", acts="""
EVAL DCNT = 0
1 | DO | NSHOW | ROW
EVAL OP = %TRIM(COP(ROW))
IF OP <> *BLANKS
EVAL KCONF = KC(ROW)
SELECT
WHEN OP = '5'
 | CALL | 'OVTOPC' | | 50
 | PARM | | KCONF
EVAL *IN50 = *OFF
WHEN (OP = '2' OR OP = '4') AND ISADM <> 'Y'
EVAL MSG = 'Only administrators can change or delete conferences.'
WHEN OP = '2'
EXSR CHGCNF
WHEN OP = '4'
EXSR DELCNF
OTHER
EVAL MSG = 'That option is not one of the choices.'
ENDSL
ENDIF
 | ENDDO
""" + delmsg('conference(s)')) + """
EVAL *INLR = *ON
* ---- one page of conferences, in the order they were added ----
LOAD | BEGSR
EVAL CLNA = *BLANKS
EVAL NMATCH = 0
EVAL BASE = PGNO * """ + str(NLST) + """
*LOVAL | SETLL | CONFREC
 | READ(N) | CONFREC
DOW NOT %EOF(OVCONFP)
EVAL NMATCH = NMATCH + 1
""" + paged(NLST) + """
 | MOVE | CFLAST | WSTMP
EXSR FMTDT
EVAL W5 = %CHAR(CFNTOP)
EVAL CLN(ROW) = %SUBST(CFNAME:1:24) + ' ' + %SUBST(CFDESC:1:29) + ' ' + W5 + ' ' + %SUBST(WDT:1:10)
EVAL KC(ROW) = CFID
ENDIF
 | READ(N) | CONFREC
ENDDO
""" + shown(NLST) + """
EVAL TTLW = %CHAR(NMATCH) + ' conference(s)'
IF NMATCH = 0
EVAL TTLW = 'There are no conferences yet.'
ENDIF
 | ENDSR
* ---- add a conference: the number is one more than the highest ----
ADDCNF | BEGSR
EVAL ENAME = *BLANKS
EVAL EDESC = *BLANKS
EVAL EMSG = 'Name the conference and say what it is about.'
DOW 1 = 1
""" + hdr('E', 'BBSCONFADD', 'Enter=Add   F12=Cancel') + """
 | EXFMT | CFEDIT
EVAL EMSG = *BLANKS
IF *IN03 = *ON OR *IN12 = *ON
LEAVE
ENDIF
IF ENAME = *BLANKS
EVAL EMSG = 'A conference needs a name.'
ITER
ENDIF
* the file is UNIQUE: if someone else took the number just now, the
* WRITE fails (indicator 50) and the next number is tried
EVAL TRIES = 0
EVAL *IN50 = *ON
DOW *IN50 = *ON AND TRIES < 5
EVAL TRIES = TRIES + 1
EVAL *IN50 = *OFF
EVAL NEWID = 1
*HIVAL | SETGT | CONFREC
 | READP(N) | CONFREC
IF NOT %EOF(OVCONFP)
EVAL NEWID = CFID + 1
ENDIF
EVAL CFID = NEWID
EVAL CFNAME = %TRIML(ENAME)
EVAL CFDESC = %TRIML(EDESC)
EVAL CFBY = PGMUSR
 | TIME | | CFSTMP
EVAL CFLAST = CFSTMP
EVAL CFNTOP = 0
 | WRITE | CONFREC | | 50
ENDDO
IF *IN50 = *ON
EVAL *IN50 = *OFF
EVAL EMSG = 'The conference could not be added.  Please try again.'
ITER
ENDIF
EVAL MSG = 'Conference ' + %TRIM(CFNAME) + ' added.'
""" + log('ADDCONF', 'CFNAME') + """
LEAVE
ENDDO
""" + INDOFF + """
 | ENDSR
CHGCNF | BEGSR
KCONF | CHAIN(N) | CONFREC
IF %FOUND(OVCONFP)
EVAL ENAME = CFNAME
EVAL EDESC = CFDESC
EVAL EMSG = 'Change the name or the description and press Enter.'
DOW 1 = 1
""" + hdr('E', 'BBSCONFCHG', 'Enter=Save   F12=Cancel') + """
 | EXFMT | CFEDIT
EVAL EMSG = *BLANKS
IF *IN03 = *ON OR *IN12 = *ON
LEAVE
ENDIF
IF ENAME = *BLANKS
EVAL EMSG = 'A conference needs a name.'
ITER
ENDIF
KCONF | CHAIN | CONFREC
IF %FOUND(OVCONFP)
EVAL CFNAME = %TRIML(ENAME)
EVAL CFDESC = %TRIML(EDESC)
 | UPDATE | CONFREC
EVAL MSG = 'Conference ' + %TRIM(CFNAME) + ' saved.'
""" + log('CHGCONF', 'CFNAME') + """
ENDIF
LEAVE
ENDDO
ENDIF
""" + INDOFF + """
 | ENDSR
* ---- delete a conference and everything in it, after YES ----
DELCNF | BEGSR
KCONF | CHAIN(N) | CONFREC
IF %FOUND(OVCONFP)
EVAL XNAME = CFNAME
EVAL XYES = *BLANKS
EVAL XMSG = *BLANKS
""" + hdr('X', 'BBSCONFDEL', 'Enter=Delete   F12=Keep it') + """
 | EXFMT | CFDEL
IF *IN03 = *OFF AND *IN12 = *OFF AND XYES = 'YES'
KCONF | CHAIN | CONFREC
IF %FOUND(OVCONFP)
 | DELETE | CONFREC
EVAL DCNT = DCNT + 1
""" + DELKEY('KCONF', 'TOPREC', 'OVTOPP') + DELKEY('KCONF', 'POSTREC', 'OVPOSTP') + DELKEY('KCONF', 'PSTLREC', 'OVPSTLP') +
  DELKEY('KCONF', 'VOTEREC', 'OVVOTEP') + delkg('KGCONF = KCONF') + log('DELCONF', 'XNAME') + """
ENDIF
ENDIF
ENDIF
""" + INDOFF + """
 | ENDSR
""")
# ---------------- OVTOPC ----------------
TCOLH = 'Opt ' + 'Subject'.ljust(37) + 'Started by'.ljust(11) + 'Posts ' + 'Last post'
s = Scr('OVTOPC')
s.lst2('TPLIST', 'T', list(range(6, 6 + NLST)), 7, 72, ttl=(4, 3, 50), col=(5, 3, 74))
s.f('TCNF', 74, 'O', 2, 3, 'DSPATR(HI)'); s.f('TDSC', 74, 'O', 3, 3, 'COLOR(TRQ)'); s.save()
prog('OVTOPC', BBSF + [('OVUSERP', 'I')], 'OVTOPC', listds('T', 72, NLST) +
 [S('PCONF', 5, 0), S('KCONF', 5, 0), S('KTOP', 5, 0), S('WTOP', 5, 0), S('WMODE', 1), S('KT', 5, 0, 'DIM(%d)' % NLST), S('W5', 5),
  S('WCONF', 30), S('ISADM', 1), S('WPOST', 5, 0, "INZ(0)")] + DC('COLH', TCOLH) +
 DC('FK1', fit('5=Read  4=Delete   or put the cursor on a topic and press Enter')) +
 DC('FK2', fit('F1=Help  F3=Exit  F5=Refresh  F6=New topic  F7/F8=Page  F12=Back')), """
*ENTRY | PLIST
 | PARM | | PCONF
KEY2T | KLIST
 | KFLD | | KCONF
 | KFLD | | KTOP
EVAL LAPP = 'CONFER'
EVAL KCONF = PCONF
""" + ADMIN + """
KCONF | CHAIN(N) | CONFREC
IF NOT %FOUND(OVCONFP)
EVAL *INLR = *ON
 | RETURN
ENDIF
EVAL WCONF = CFNAME
EVAL TDSC = CFDESC
* centre the conference name on line 2
EVAL NLEN = %LEN(%TRIM(WCONF))
EVAL TCNF = *BLANKS
EVAL %SUBST(TCNF:%DIV(74 - NLEN:2) + 1:NLEN) = %TRIM(WCONF)
""" + listmain('T', 'TPLIST', 'BBSTOPIC', deflt='5', r0=6, lcol=7, n=NLST, keys="""
IF *IN05 = *ON
ITER
ENDIF
IF *IN06 = *ON
EVAL WMODE = 'N'
EVAL WTOP = 0
EXSR CALLP
EVAL PGNO = 0
ITER
ENDIF
""", acts="""
EVAL DCNT = 0
1 | DO | NSHOW | ROW
EVAL OP = %TRIM(TOP(ROW))
IF OP <> *BLANKS
EVAL KTOP = KT(ROW)
SELECT
WHEN OP = '5'
EVAL WMODE = 'R'
EVAL WTOP = KTOP
EXSR CALLP
WHEN OP = '4'
EXSR DELTOP
OTHER
EVAL MSG = 'Use 5 to read a topic or 4 to delete one.'
ENDSL
ENDIF
 | ENDDO
""" + delmsg('topic(s)')) + """
EVAL *INLR = *ON
CALLP | BEGSR
 | CALL | 'OVPOST' | | 50
 | PARM | | WMODE
 | PARM | | KCONF
 | PARM | | WTOP
 | PARM | | WPOST
IF *IN50 = *ON
EVAL MSG = 'Program OVPOST could not be run.'
EVAL *IN50 = *OFF
ENDIF
 | ENDSR
* ---- one page of topics, the newest (highest number) first ----
LOAD | BEGSR
EVAL TLNA = *BLANKS
EVAL NMATCH = 0
EVAL BASE = PGNO * """ + str(NLST) + """
KCONF | SETGT | TOPREC
KCONF | READPE(N) | TOPREC
DOW NOT %EOF(OVTOPP)
EVAL NMATCH = NMATCH + 1
""" + paged(NLST) + """
 | MOVE | TPLAST | WSTMP
EXSR FMTDT
EVAL W5 = %CHAR(TPNPST)
EVAL TLN(ROW) = %SUBST(TPSUBJ:1:36) + ' ' + TPBY + ' ' + W5 + ' ' + WDT
EVAL KT(ROW) = TPID
ENDIF
KCONF | READPE(N) | TOPREC
ENDDO
""" + shown(NLST) + """
EVAL TTLW = %CHAR(NMATCH) + ' topic(s), the newest first'
IF NMATCH = 0
EVAL TTLW = 'No topics yet.  Press F6 to start the first one.'
ENDIF
 | ENDSR
* ---- delete a topic: its author may until it has replies ----
DELTOP | BEGSR
KEY2T | CHAIN | TOPREC
IF %FOUND(OVTOPP)
IF ISADM <> 'Y' AND TPBY <> PGMUSR
 | UNLOCK | OVTOPP
EVAL MSG = 'You can only delete topics you started.'
ELSE
IF ISADM <> 'Y' AND TPNPST > 1
 | UNLOCK | OVTOPP
EVAL MSG = 'This topic has replies.  Only an administrator can delete it now.'
ELSE
 | DELETE | TOPREC
EVAL DCNT = DCNT + 1
""" + DELKEY('KEY2T', 'POSTREC', 'OVPOSTP') + DELKEY('KEY2T', 'PSTLREC', 'OVPSTLP') + DELKEY('KEY2T', 'VOTEREC', 'OVVOTEP') + delkg('KGCONF = KCONF AND KGTOP = KTOP') + """
KCONF | CHAIN | CONFREC
IF %FOUND(OVCONFP)
IF CFNTOP > 0
EVAL CFNTOP = CFNTOP - 1
ENDIF
 | UPDATE | CONFREC
ENDIF
ENDIF
ENDIF
ENDIF
 | ENDSR
""")
# ---------------- OVPOST: the reader and the editor ----------------
s = Scr('OVPOST')
s.edit('TPNEW', 'N'); s.f('NCNF', 74, 'O', 3, 3, 'DSPATR(HI)'); s.inp('Subject', 'NSUBJ', 50, 5)
s.t(7, 3, 'Press Enter to write the opening post.  The topic is created when', 'COLOR(BLU)')
s.t(8, 3, 'you post it.', 'COLOR(BLU)')
EPL = 17  # editor lines on one screen, rows 4 to 20
s.rec('PSEDIT', 'ROLLUP(27)', 'ROLLDOWN(28)'); s.f('EHDR', 78, 'O', 1, 2, 'DSPATR(HI)'); s.f('EINF', 74, 'O', 2, 3, 'DSPATR(HI)')
s.t(3, 3, '....+....1....+....2....+....3....+....4....+....5....+....6....+....7....+.', 'COLOR(BLU)')
for i in range(1, EPL + 1): s.f('ED%02d' % i, 76, 'B', 3 + i, 3, 'CHECK(LC)')
s.f('EMSG', 74, 'O', 21, 3, 'DSPATR(HI)'); s.f('EFK1', 78, 'O', 22, 2, 'COLOR(BLU)'); s.f('EFK2', 78, 'O', 23, 2, 'COLOR(BLU)')
# the topic is one text: NROW lines on rows 4 to 21; the header line of
# each post is bright (indicators 61 and up, one per row)
NROW = 18
s.rec('PSREAD', 'ROLLUP(27)', 'ROLLDOWN(28)'); s.f('RHDR', 78, 'O', 1, 2, 'DSPATR(HI)'); s.f('RTTL', 74, 'O', 2, 3, 'DSPATR(HI)')
s.f('RINF', 74, 'O', 3, 3, 'COLOR(TRQ)')
for i in range(1, NROW + 1): s.f('RL%02d' % i, 76, 'O', 3 + i, 3, (' %02d' % (60 + i), 'DSPATR(HI)'))
s.f('RFK1', 78, 'O', 22, 2, 'COLOR(BLU)'); s.f('RFK2', 78, 'O', 23, 2, 'COLOR(BLU)')
s.save()
NPL = 200  # lines in one post
def progn(*a):
    # the body says @NPL@ wherever it means the number of lines in a post
    # ... and @EPL@ for the editor's lines on one screen, @ETOP@ for its last top line
    a = list(a); a[4] = a[4].replace('@NPL@', str(NPL)).replace('@EPL@', str(EPL)).replace('@ETOP@', str(NPL - EPL + 1)).replace('@NROW@', str(NROW)); prog(*a)
progn('OVPOST', BBSF + [('OVKARMP', 'U'), ('OVUSERP', 'I')], 'OVPOST',
 arrds('EDA', 'ED', 76, ['ED%02d' % i for i in range(1, EPL + 1)]) + arrds('RLA', 'RL', 76, ['RL%02d' % i for i in range(1, NROW + 1)]) +
 [S('PMODE', 1), S('PCONF', 5, 0), S('PTOP', 5, 0), S('PPOST', 5, 0), S('START', 5, 0), S('KCONF', 5, 0), S('KTOP', 5, 0), S('KPOST', 5, 0),
  S('TXT', 76, kw='DIM(%d)' % NPL), S('NLINES', 5, 0), S('TOPL', 5, 0), S('IDX', 5, 0), S('CLN', 5, 0), S('DIRTY', 1), S('WARN', 1),
  S('SAVED', 1), S('POSTED', 1), S('ETTL', 70), S('WSUBJ', 50), S('WCONF', 30), S('ISADM', 1), S('TRIES', 5, 0), S('NEWID', 5, 0),
  S('NPOST', 5, 0), S('CURP', 5, 0), S('LAST', 7, 0), S('AKARM', 7, 0), S('MYV', 1), S('MYK', 1),
  S('TOPV', 7, 0), S('NBUF', 7, 0), S('LINE0', 7, 0), S('PLEN', 5, 0), S('LN', 7, 0), S('R', 5, 0), S('WANTP', 5, 0), S('KSEQ', 5, 0),
  S('HLINE', 76), S('TAG', 11), S('RMSG', 74), S('RP', 5, 0, 'DIM(%d)' % NROW),
  S('NEWV', 1), S('OLDV', 1), S('SETV', 1), S('VFND', 1), S('WAUTH', 10), S('WSTAMP', 'Z')] +
 DC('EK1', fit('F6=Insert line at cursor   F9=Delete line at cursor   F7/F8 or Roll=Page')) +
 DC('EK2', fit('F1=Help   F10=Post it   F3/F12=Cancel')) +
 DC('RK1', fit('Enter/F8=Read on  F7=Back  F6=Reply  F5=Refresh  F12=Topics  F3=Exit  F1=Help')) +
 DC('RK2', fit('Cursor on a post, then:  F9=Edit  F10=Like  F11=Dislike  F4=Give karma')), """
*ENTRY | PLIST
 | PARM | | PMODE
 | PARM | | PCONF
 | PARM | | PTOP
 | PARM | | PPOST
* keys: a topic, one post of it, and this user's vote on that post
KEY2T | KLIST
 | KFLD | | KCONF
 | KFLD | | KTOP
KEY3 | KLIST
 | KFLD | | KCONF
 | KFLD | | KTOP
 | KFLD | | KPOST
KEYL | KLIST
 | KFLD | | KCONF
 | KFLD | | KTOP
 | KFLD | | KPOST
 | KFLD | | KSEQ
KEY4 | KLIST
 | KFLD | | KCONF
 | KFLD | | KTOP
 | KFLD | | KPOST
 | KFLD | | KUSER
EVAL LAPP = 'CONFER'
EVAL KCONF = PCONF
EVAL KTOP = PTOP
* the reader opens at post START: the one a search found, else the first
EVAL START = 1
IF PMODE = 'R' AND PPOST > 1
EVAL START = PPOST
ENDIF
""" + ADMIN + """
KCONF | CHAIN(N) | CONFREC
IF %FOUND(OVCONFP)
EVAL WCONF = CFNAME
IF PMODE = 'N'
EXSR NEWTOP
ELSE
EXSR READER
ENDIF
ENDIF
EVAL *INLR = *ON
* ---- a new topic: the subject, then the opening post ----
NEWTOP | BEGSR
EVAL NSUBJ = *BLANKS
EVAL NCNF = 'Conference: ' + WCONF
EVAL NMSG = 'Type the subject of the new topic and press Enter.'
DOW 1 = 1
""" + hdr('N', 'BBSNEWTOP', 'Enter=Write the opening post   F12=Cancel') + """
 | EXFMT | TPNEW
EVAL NMSG = *BLANKS
IF *IN03 = *ON OR *IN12 = *ON
LEAVE
ENDIF
IF NSUBJ = *BLANKS
EVAL NMSG = 'A topic needs a subject.'
ITER
ENDIF
EVAL WSUBJ = %TRIML(NSUBJ)
EVAL TXT = *BLANKS
EVAL NLINES = 0
EVAL ETTL = 'New topic: ' + WSUBJ
EXSR EDITOR
IF SAVED = '1'
EXSR WRTOP
IF POSTED = '0'
EVAL NMSG = 'The topic could not be saved.  Please try again.'
ITER
ENDIF
ENDIF
LEAVE
ENDDO
""" + INDOFF + """
 | ENDSR
* ---- write the topic, then its opening post from TXT ----
WRTOP | BEGSR
EVAL TRIES = 0
EVAL *IN50 = *ON
DOW *IN50 = *ON AND TRIES < 5
EVAL TRIES = TRIES + 1
EVAL *IN50 = *OFF
EVAL NEWID = 1
KCONF | SETGT | TOPREC
KCONF | READPE(N) | TOPREC
IF NOT %EOF(OVTOPP)
EVAL NEWID = TPID + 1
ENDIF
EVAL TPCONF = KCONF
EVAL TPID = NEWID
EVAL TPSUBJ = WSUBJ
EVAL TPBY = PGMUSR
 | TIME | | TPSTMP
EVAL TPLAST = TPSTMP
EVAL TPLBY = PGMUSR
EVAL TPNPST = 0
 | WRITE | TOPREC | | 50
ENDDO
IF *IN50 = *OFF
EVAL KTOP = NEWID
* posts, lines or votes left under this number by an older topic go first
""" + DELKEY('KEY2T', 'POSTREC', 'OVPOSTP') + DELKEY('KEY2T', 'PSTLREC', 'OVPSTLP') + DELKEY('KEY2T', 'VOTEREC', 'OVVOTEP') + delkg('KGCONF = KCONF AND KGTOP = KTOP') + """
EXSR WRPOST
IF POSTED = '1'
KCONF | CHAIN | CONFREC
IF %FOUND(OVCONFP)
EVAL CFNTOP = CFNTOP + 1
 | UPDATE | CONFREC
ENDIF
""" + log('NEWTOPIC', 'WSUBJ') + """
EXSR READER
ELSE
* no opening post, so no topic either
KEY2T | CHAIN | TOPREC
IF %FOUND(OVTOPP)
 | DELETE | TOPREC
ENDIF
ENDIF
ENDIF
EVAL *IN50 = *OFF
 | ENDSR
* ---- TXT becomes the next post of topic KTOP; POSTED = 1 if done ----
WRPOST | BEGSR
EVAL POSTED = '0'
* the topic may have been deleted while the post was being written
KEY2T | CHAIN(N) | TOPREC
EVAL TRIES = 0
EVAL *IN50 = *ON
IF NOT %FOUND(OVTOPP)
EVAL TRIES = 5
ENDIF
DOW *IN50 = *ON AND TRIES < 5
EVAL TRIES = TRIES + 1
EVAL *IN50 = *OFF
EVAL NEWID = 1
KEY2T | SETGT | POSTREC
KEY2T | READPE(N) | POSTREC
IF NOT %EOF(OVPOSTP)
EVAL NEWID = PSID + 1
ENDIF
EVAL PSCONF = KCONF
EVAL PSTOP = KTOP
EVAL PSID = NEWID
EVAL PSBY = PGMUSR
 | TIME | | PSSTMP
EVAL PSEDTS = PSSTMP
EVAL PSNLIN = NLINES
EVAL PSLIKE = 0
EVAL PSDISL = 0
 | WRITE | POSTREC | | 50
ENDDO
IF *IN50 = *OFF
EVAL KPOST = NEWID
EVAL WSTAMP = PSSTMP
EXSR WRLINES
EVAL POSTED = '1'
KEY2T | CHAIN | TOPREC
IF %FOUND(OVTOPP)
EVAL TPNPST = TPNPST + 1
EVAL TPLAST = WSTAMP
EVAL TPLBY = PGMUSR
 | UPDATE | TOPREC
ENDIF
KCONF | CHAIN | CONFREC
IF %FOUND(OVCONFP)
EVAL CFLAST = WSTAMP
 | UPDATE | CONFREC
ENDIF
ENDIF
EVAL *IN50 = *OFF
 | ENDSR
* ---- replace the stored lines of post KPOST with TXT ----
WRLINES | BEGSR
""" + DELKEY('KEY3', 'PSTLREC', 'OVPSTLP') + """
1 | DO | NLINES | I
EVAL PLCONF = KCONF
EVAL PLTOP = KTOP
EVAL PLPOST = KPOST
EVAL PLSEQ = I
EVAL PLTEXT = TXT(I)
 | WRITE | PSTLREC
 | ENDDO
 | ENDSR
* ---- the editor works on TXT and NLINES; SAVED = 1 when F10 posts ----
EDITOR | BEGSR
EVAL TOPL = 1
EVAL DIRTY = '0'
EVAL WARN = '0'
EVAL SAVED = '0'
EVAL EMSG = 'Type your post, then press F10 to post it.'
DOW 1 = 1
1 | DO | @EPL@ | I
EVAL ED(I) = TXT(TOPL + I - 1)
 | ENDDO
EVAL HDRID = 'BBSEDIT'
EXSR HDR
EVAL EHDR = HDRLN
EVAL EINF = 'Lines ' + %CHAR(TOPL) + '-' + %CHAR(TOPL + @EPL@ - 1) + ' of @NPL@   ' + ETTL
EVAL EFK1 = EK1
EVAL EFK2 = EK2
 | EXFMT | PSEDIT
EXSR CSR
EVAL EMSG = *BLANKS
IF *IN03 = *ON OR *IN12 = *ON
IF DIRTY = '1' AND WARN = '0'
EVAL WARN = '1'
EVAL EMSG = 'Not posted.  F10 posts it.  F3 or F12 again throws it away.'
""" + INDOFF + """
ITER
ENDIF
LEAVE
ENDIF
EVAL WARN = '0'
* take what was typed on the screen into the post
1 | DO | @EPL@ | I
EVAL IDX = TOPL + I - 1
IF ED(I) <> TXT(IDX)
EVAL TXT(IDX) = ED(I)
EVAL DIRTY = '1'
ENDIF
IF ED(I) <> *BLANKS AND IDX > NLINES
EVAL NLINES = IDX
ENDIF
 | ENDDO
* CLN is the post line under the cursor, 0 when not on a text line
EVAL CLN = 0
IF CSRROW >= 4 AND CSRROW <= 20
EVAL CLN = TOPL + CSRROW - 4
ENDIF
SELECT
* Roll Down and F7 show earlier lines, Roll Up and F8 later ones
WHEN *IN07 = *ON OR *IN28 = *ON
EVAL TOPL = TOPL - @EPL@
IF TOPL < 1
EVAL TOPL = 1
ENDIF
WHEN *IN08 = *ON OR *IN27 = *ON
* the last screen starts at line @ETOP@, so every line up to @NPL@ is reachable
IF TOPL < @ETOP@
EVAL TOPL = TOPL + @EPL@
IF TOPL > @ETOP@
EVAL TOPL = @ETOP@
ENDIF
ELSE
EVAL EMSG = 'A post has room for @NPL@ lines.'
ENDIF
WHEN *IN06 = *ON AND CLN > 0
IF NLINES >= @NPL@
EVAL EMSG = 'The post is full at @NPL@ lines.'
ELSE
* move every line from the cursor down by one
EVAL J = @NPL@ - 1
DOW J >= CLN
EVAL TXT(J + 1) = TXT(J)
EVAL J = J - 1
ENDDO
EVAL TXT(CLN) = *BLANKS
IF CLN <= NLINES
EVAL NLINES = NLINES + 1
ENDIF
EVAL DIRTY = '1'
ENDIF
WHEN *IN09 = *ON AND CLN > 0
EVAL J = CLN
DOW J < @NPL@
EVAL TXT(J) = TXT(J + 1)
EVAL J = J + 1
ENDDO
EVAL TXT(@NPL@) = *BLANKS
IF CLN <= NLINES
EVAL NLINES = NLINES - 1
ENDIF
EVAL DIRTY = '1'
WHEN *IN10 = *ON
DOW NLINES > 0 AND TXT(NLINES) = *BLANKS
EVAL NLINES = NLINES - 1
ENDDO
IF NLINES = 0
EVAL EMSG = 'There is nothing to post yet.'
ELSE
EVAL SAVED = '1'
LEAVE
ENDIF
ENDSL
ENDDO
""" + INDOFF + """
 | ENDSR
* ---- NPOST = posts in the topic (posts are never removed) ----
COUNTP | BEGSR
EVAL NPOST = 0
EVAL WSUBJ = *BLANKS
KEY2T | CHAIN(N) | TOPREC
IF %FOUND(OVTOPP)
EVAL WSUBJ = TPSUBJ
KEY2T | SETGT | POSTREC
KEY2T | READPE(N) | POSTREC
IF NOT %EOF(OVPOSTP)
EVAL NPOST = PSID
ENDIF
ENDIF
 | ENDSR
* ---- post KPOST into TXT, with its author's karma and my vote ----
LOADP | BEGSR
EVAL TXT = *BLANKS
EVAL NLINES = 0
KEY3 | CHAIN(N) | POSTREC
KEY3 | SETLL | PSTLREC
KEY3 | READE(N) | PSTLREC
DOW NOT %EOF(OVPSTLP) AND NLINES < @NPL@
EVAL NLINES = NLINES + 1
EVAL TXT(NLINES) = PLTEXT
KEY3 | READE(N) | PSTLREC
ENDDO
EVAL AKARM = 0
PSBY | CHAIN(N) | KARMREC
IF %FOUND(OVKARMP)
EVAL AKARM = KAPTS
ENDIF
EVAL MYV = ' '
EVAL MYK = ' '
KEY4 | CHAIN(N) | VOTEREC
IF %FOUND(OVVOTEP)
EVAL MYV = VTVOTE
EVAL MYK = VTKARM
ENDIF
 | ENDSR
* ---- the reader: the whole topic as one text, @NROW@ lines at a time ----
* TOPV is the line of the topic at the top of the screen.  Each post adds
* a header line, its PSNLIN lines of text and one empty line, so the
* length of the topic is known from the post records alone, and only the
* @NROW@ lines on the screen are read from the post lines.
READER | BEGSR
EVAL TOPV = 1
EVAL RMSG = *BLANKS
* START is the post a search found: open the topic there
EVAL WANTP = START
EVAL START = 1
IF WANTP > 1
EXSR FINDP
ENDIF
DOW 1 = 1
EXSR RENDER
IF NPOST = 0
LEAVE
ENDIF
* the topic may have got shorter (a post was changed): stay inside it
IF TOPV > NBUF
EVAL TOPV = NBUF - @NROW@ + 1
IF TOPV < 1
EVAL TOPV = 1
ENDIF
EXSR RENDER
ENDIF
EVAL HDRID = 'BBSREAD'
EXSR HDR
EVAL RHDR = HDRLN
EVAL RTTL = %TRIMR(WCONF) + ' > ' + WSUBJ
EVAL LAST = TOPV + @NROW@ - 1
IF LAST > NBUF
EVAL LAST = NBUF
ENDIF
* line 3: a message, else where we are and whether more follows
IF RMSG <> *BLANKS
EVAL RINF = RMSG
ELSE
IF LAST < NBUF
EVAL RINF = 'Lines ' + %CHAR(TOPV) + '-' + %CHAR(LAST) + ' of ' + %CHAR(NBUF) + '.   MORE BELOW: Enter or F8 reads on.'
ELSE
EVAL RINF = 'End of the topic, ' + %CHAR(NPOST) + ' post(s).  F6 writes a reply.'
ENDIF
ENDIF
EVAL RFK1 = RK1
EVAL RFK2 = RK2
 | EXFMT | PSREAD
EXSR CSR
EVAL RMSG = *BLANKS
IF *IN03 = *ON OR *IN12 = *ON
LEAVE
ENDIF
* the post the cursor is on, else the first post on the screen
EVAL CURP = 0
IF CSRROW >= 4 AND CSRROW <= @NROW@ + 3
EVAL CURP = RP(CSRROW - 3)
ENDIF
IF CURP = 0
EVAL CURP = RP(1)
ENDIF
EVAL KPOST = CURP
SELECT
WHEN *IN07 = *ON OR *IN28 = *ON
IF TOPV > 1
EVAL TOPV = TOPV - @NROW@
IF TOPV < 1
EVAL TOPV = 1
ENDIF
ELSE
EVAL RMSG = 'This is the start of the topic.'
ENDIF
WHEN *IN06 = *ON
EXSR REPLY
WHEN *IN05 = *ON
EVAL RMSG = *BLANKS
WHEN *IN09 = *ON AND CURP > 0
EXSR LOADP
EXSR EDPOST
WHEN *IN10 = *ON AND CURP > 0
EXSR LOADP
EVAL NEWV = 'L'
EXSR VOTE
WHEN *IN11 = *ON AND CURP > 0
EXSR LOADP
EVAL NEWV = 'D'
EXSR VOTE
WHEN *IN04 = *ON AND CURP > 0
EXSR LOADP
EXSR KARMA
OTHER
* Enter, F8 and Roll Up read on
IF TOPV + @NROW@ <= NBUF
EVAL TOPV = TOPV + @NROW@
ELSE
EVAL RMSG = 'You are at the end of the topic.  F6 writes a reply.'
ENDIF
ENDSL
* say which post a vote or karma point was for
IF (*IN10 = *ON OR *IN11 = *ON OR *IN04 = *ON) AND RMSG <> *BLANKS
EVAL RMSG = 'Post #' + %CHAR(CURP) + ': ' + RMSG
ENDIF
ENDDO
""" + INDOFF + """
 | ENDSR
* ---- the @NROW@ screen lines from line TOPV; NBUF = lines in the topic ----
* RP(row) is the post a screen row belongs to.
RENDER | BEGSR
EXSR COUNTP
EVAL RLA = *BLANKS
EVAL RP = 0
""" + CLRIND + """
EVAL LINE0 = 0
KEY2T | SETLL | POSTREC
KEY2T | READE(N) | POSTREC
DOW NOT %EOF(OVPOSTP)
* this post covers topic lines LINE0+1 to LINE0+PLEN
EVAL PLEN = PSNLIN + 2
IF LINE0 + PLEN >= TOPV AND LINE0 < TOPV + @NROW@
1 | DO | PLEN | J
EVAL LN = LINE0 + J
IF LN >= TOPV AND LN < TOPV + @NROW@
EVAL R = LN - TOPV + 1
EVAL RP(R) = PSID
SELECT
WHEN J = 1
EXSR POSTHD
EVAL RL(R) = HLINE
EVAL *IN(60 + R) = *ON
WHEN J <= PSNLIN + 1
EVAL KPOST = PSID
EVAL KSEQ = J - 1
KEYL | CHAIN(N) | PSTLREC
IF %FOUND(OVPSTLP)
EVAL RL(R) = PLTEXT
ENDIF
ENDSL
ENDIF
 | ENDDO
ENDIF
EVAL LINE0 = LINE0 + PLEN
KEY2T | READE(N) | POSTREC
ENDDO
EVAL NBUF = LINE0
 | ENDSR
* ---- the header line of the post in POSTREC ----
POSTHD | BEGSR
EVAL AKARM = 0
PSBY | CHAIN(N) | KARMREC
IF %FOUND(OVKARMP)
EVAL AKARM = KAPTS
ENDIF
 | MOVE | PSSTMP | WSTMP
EXSR FMTDT
EVAL TAG = *BLANKS
IF PSID = NPOST
EVAL TAG = 'LAST POST'
ENDIF
IF PSID = 1
EVAL TAG = 'FIRST POST'
ENDIF
EVAL HLINE = '#' + %CHAR(PSID)
IF TAG <> *BLANKS
EVAL HLINE = %TRIMR(HLINE) + ' ' + TAG
ENDIF
* the date as MM/DD/YY HH:MM
EVAL HLINE = %TRIMR(HLINE) + '  ' + %TRIMR(PSBY) + ', karma ' + %CHAR(AKARM) + '  ' + %SUBST(WDT:1:6) + %SUBST(WDT:9:8) + '  likes ' + %CHAR(PSLIKE) + '  dislikes ' + %CHAR(PSDISL)
 | ENDSR
* ---- TOPV = the header line of post WANTP ----
FINDP | BEGSR
EVAL LINE0 = 0
KEY2T | SETLL | POSTREC
KEY2T | READE(N) | POSTREC
DOW NOT %EOF(OVPOSTP)
IF PSID = WANTP
EVAL TOPV = LINE0 + 1
LEAVE
ENDIF
EVAL LINE0 = LINE0 + PSNLIN + 2
KEY2T | READE(N) | POSTREC
ENDDO
 | ENDSR
REPLY | BEGSR
EVAL TXT = *BLANKS
EVAL NLINES = 0
EVAL ETTL = 'Reply to: ' + WSUBJ
EXSR EDITOR
IF SAVED = '1'
EXSR WRPOST
IF POSTED = '1'
EVAL WANTP = KPOST
EXSR FINDP
EVAL RMSG = 'Your reply was posted.'
""" + log('REPLY', 'WSUBJ') + """
ELSE
EVAL RMSG = 'Not posted: the topic was deleted, or it is busy.  Try again.'
ENDIF
ELSE
EVAL RMSG = 'Nothing was posted.'
ENDIF
 | ENDSR
* ---- change a post: its author, or an administrator ----
EDPOST | BEGSR
IF PSBY <> PGMUSR AND ISADM <> 'Y'
EVAL RMSG = 'You can only change your own posts.'
ELSE
EVAL ETTL = 'Changing post ' + %CHAR(KPOST) + ' of: ' + WSUBJ
EXSR EDITOR
IF SAVED = '1'
EXSR WRLINES
KEY3 | CHAIN | POSTREC
IF %FOUND(OVPOSTP)
EVAL PSNLIN = NLINES
 | TIME | | PSEDTS
 | UPDATE | POSTREC
ENDIF
EVAL RMSG = 'The post was changed.'
""" + log('CHGPOST', 'WSUBJ') + """
ELSE
EVAL RMSG = 'The post was not changed.'
ENDIF
ENDIF
 | ENDSR
* ---- like (NEWV = L) or dislike (D); the same key takes it back ----
VOTE | BEGSR
IF PSBY = PGMUSR
EVAL RMSG = 'You cannot vote on your own post.'
ELSE
EVAL OLDV = ' '
EVAL VFND = '0'
KEY4 | CHAIN | VOTEREC
IF %FOUND(OVVOTEP)
EVAL VFND = '1'
EVAL OLDV = VTVOTE
ENDIF
EVAL SETV = NEWV
IF OLDV = NEWV
EVAL SETV = ' '
ENDIF
IF VFND = '1'
EVAL VTVOTE = SETV
 | TIME | | VTSTMP
 | UPDATE | VOTEREC
ELSE
EVAL VTCONF = KCONF
EVAL VTTOP = KTOP
EVAL VTPOST = KPOST
EVAL VTUSER = KUSER
EVAL VTVOTE = SETV
EVAL VTKARM = ' '
 | TIME | | VTSTMP
 | WRITE | VOTEREC | | 50
ENDIF
* move the counts on the post from the old vote to the new one; not when
* the vote could not be written (the same user voting in two sessions)
IF *IN50 = *ON
EVAL *IN50 = *OFF
EVAL SETV = OLDV
EVAL RMSG = 'Your vote could not be saved.  Please try again.'
ELSE
KEY3 | CHAIN | POSTREC
IF %FOUND(OVPOSTP)
IF OLDV = 'L' AND PSLIKE > 0
EVAL PSLIKE = PSLIKE - 1
ENDIF
IF OLDV = 'D' AND PSDISL > 0
EVAL PSDISL = PSDISL - 1
ENDIF
IF SETV = 'L'
EVAL PSLIKE = PSLIKE + 1
ENDIF
IF SETV = 'D'
EVAL PSDISL = PSDISL + 1
ENDIF
 | UPDATE | POSTREC
ENDIF
SELECT
WHEN SETV = 'L'
EVAL RMSG = 'You like this post.'
WHEN SETV = 'D'
EVAL RMSG = 'You dislike this post.'
OTHER
EVAL RMSG = 'Your vote was taken back.'
ENDSL
ENDIF
ENDIF
 | ENDSR
* ---- give the author of the post a karma point: once per post ----
* OVKGIVP is UNIQUE on giver and post, so the WRITE itself refuses a
* second point for one post (indicator 50), even from another session.
KARMA | BEGSR
IF PSBY = PGMUSR
EVAL RMSG = 'You cannot give karma to yourself.'
ELSE
EVAL WAUTH = PSBY
EVAL KGFROM = KUSER
EVAL KGCONF = KCONF
EVAL KGTOP = KTOP
EVAL KGPOST = KPOST
EVAL KGTO = WAUTH
 | TIME | | KGSTMP
 | WRITE | KGIVREC | | 50
IF *IN50 = *ON
EVAL *IN50 = *OFF
EVAL RMSG = 'You already gave a karma point for this post.'
ELSE
WAUTH | CHAIN | KARMREC
IF %FOUND(OVKARMP)
EVAL KAPTS = KAPTS + 1
 | TIME | | KALAST
 | UPDATE | KARMREC
ELSE
EVAL KAUSER = WAUTH
EVAL KAPTS = 1
 | TIME | | KALAST
 | WRITE | KARMREC | | 50
* someone else wrote the record first: add to theirs
IF *IN50 = *ON
EVAL *IN50 = *OFF
WAUTH | CHAIN | KARMREC
IF %FOUND(OVKARMP)
EVAL KAPTS = KAPTS + 1
 | UPDATE | KARMREC
ENDIF
ENDIF
ENDIF
EVAL RMSG = 'You gave ' + %TRIM(WAUTH) + ' a karma point.'
""" + log('KARMA', "'Gave a point to ' + WAUTH") + """
ENDIF
ENDIF
 | ENDSR
""")
