MENUSEL = """
EVAL SEL = %TRIML(@F@)
EVAL SELN = 0
IF SEL = *BLANKS
IF CSRROW >= 6 AND CSRROW <= @LAST@
EVAL SELN = CSRROW - 5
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
"""
# Every administration program checks that its caller is an active
# administrator.  The menu checks too, but anyone with a command line could
# otherwise CALL a program such as OVUSRM directly.
ADMCHK = """
PGMUSR | CHAIN(N) | USERREC
IF NOT %FOUND(OVUSERP) OR USADM <> 'Y' OR USSTAT <> 'A'
EVAL *INLR = *ON
 | RETURN
ENDIF
"""
# ---------------- OVADM ----------------
s = Scr('OVADM'); s.rec('AMENU'); s.f('AHDR', 78, 'O', 1, 2, 'DSPATR(HI)'); s.f('ABAR', 78, 'O', 2, 2, 'DSPATR(RI)', 'COLOR(RED)')
s.f('AINF1', 74, 'O', 4, 3, 'COLOR(TRQ)')
for i, tx in enumerate([' 1. Users', ' 2. Groups', ' 3. Activity log', ' 4. Statistics', ' 5. Clean up old items',
    ' 6. Send a notice to every display', ' 7. System status', ' 8. Active jobs', ' 9. Disk status', '10. All printed output',
    '11. System operator messages', '12. Conferences']): s.t(6 + i, 6, tx)
s.t(20, 3, '===>'); s.f('ASEL', 3, 'B', 20, 8, 'DSPATR(UL)'); s.f('AMSG', 74, 'O', 22, 3, 'DSPATR(HI)'); s.f('AFK', 78, 'O', 23, 2, 'COLOR(BLU)')
s.edit('APURGE', 'P'); s.t(4, 3, 'Old items are deleted for every user.  This cannot be undone.', 'COLOR(RED)')
s.inp('Delete read messages and mail older than (days)', 'PDAYS', 3, 6, lc=False, pos=56)
s.inp('Delete activity log entries older than (days)', 'LDAYS', 3, 8, lc=False, pos=56)
s.edit('ANOTE', 'N'); s.t(4, 3, 'The notice appears on every display, with an alarm.', 'COLOR(BLU)')
s.f('NTEXT', 74, 'B', 7, 3, 'CHECK(LC)', 'DSPATR(UL)'); s.save()
def purge(rec, pfn, stmp, cond):
    c1 = ("IF %s\n" % cond) if cond else ''
    c2 = "ENDIF\n" if cond else ''
    return ("*LOVAL | SETLL | %s\n | READ | %s\nDOW NOT %%EOF(%s) AND %s < TS\n" % (rec, rec, pfn, stmp) + c1 +
            " | DELETE | %s\nEVAL DCNT = DCNT + 1\n" % rec + c2 + " | READ | %s\nENDDO\n | UNLOCK | %s\n" % (rec, pfn))
prog('OVADM', [('OVUSERP', 'I'), ('OVMSGP', 'U'), ('OVMAILP', 'U'), ('OVLOGP', 'U'), ('OVMDELP', 'U')], 'OVADM',
 [S('SEL', 3), S('SELN', 5, 0), S('PGMNAM', 10), S('DAYS1', 5, 0), S('DAYS2', 5, 0)], """
MKEY | KLIST
 | KFLD | | DXSTMP
 | KFLD | | DXTO
EVAL LAPP = 'ADMIN'
""" + ADMCHK + """
DOW *IN03 = *OFF
EVAL HDRID = 'OFCADM'
EXSR HDR
EVAL AHDR = HDRLN
EVAL ABAR = *BLANKS
EVAL %SUBST(ABAR:27:25) = 'A D M I N I S T R A T O R'
 | TIME | | TS
 | MOVE | TS | WSTMP
EXSR FMTDT
EVAL AINF1 = 'Signed on as ' + %TRIM(PGMUSR) + ' on ' + %TRIM(SYSNAM) + ' at ' + WDT
EVAL ASEL = *BLANKS
EVAL AMSG = MSG
EVAL AFK = 'F1=Help  F3=Exit   Type a number, or put the cursor on a line, and press Enter'
EVAL MSG = *BLANKS
 | EXFMT | AMENU
EXSR CSR
IF *IN03 = *ON OR *IN12 = *ON
LEAVE
ENDIF
""" + MENUSEL.replace('@F@', 'ASEL').replace('@LAST@', '17') + """
EVAL PGMNAM = *BLANKS
EVAL CMD = *BLANKS
SELECT
WHEN SELN = 0
ITER
WHEN SELN = 1
EVAL PGMNAM = 'OVUSRM'
WHEN SELN = 2
EVAL PGMNAM = 'OVGRPM'
WHEN SELN = 3
EVAL PGMNAM = 'OVLOGV'
WHEN SELN = 4
EVAL PGMNAM = 'OVSTAT'
WHEN SELN = 5
EXSR PURGE
WHEN SELN = 6
EXSR NOTICE
WHEN SELN = 7
EVAL CMD = 'DSPSYSSTS'
WHEN SELN = 8
EVAL CMD = 'WRKACTJOB'
WHEN SELN = 9
EVAL CMD = 'WRKDSKSTS'
WHEN SELN = 10
EVAL CMD = 'WRKSPLF SELECT(*ALL)'
WHEN SELN = 11
EVAL CMD = 'DSPMSG MSGQ(QSYSOPR)'
WHEN SELN = 12
EVAL PGMNAM = 'OVCONF'
OTHER
EVAL MSG = 'That is not one of the choices.'
ENDSL
IF PGMNAM <> *BLANKS
 | CALL | PGMNAM | | 50
IF *IN50 = *ON
EVAL MSG = 'Program ' + %TRIM(PGMNAM) + ' could not be run.'
ENDIF
EVAL *IN50 = *OFF
ENDIF
IF CMD <> *BLANKS
EXSR RUNCMD
IF *IN50 = *ON
EVAL MSG = 'That command could not be run.  You may lack authority.'
ENDIF
EVAL *IN50 = *OFF
ENDIF
ENDDO
EVAL *INLR = *ON
* ---- delete old items ----
PURGE | BEGSR
EVAL PDAYS = '30'
EVAL LDAYS = '90'
""" + hdr('P', 'OFCPURGE', 'Enter=Delete old items   F12=Cancel') + """
EVAL PMSG = *BLANKS
 | EXFMT | APURGE
IF *IN03 = *OFF AND *IN12 = *OFF
EVAL NERR = '0'
EVAL NSTR = %TRIML(PDAYS)
EXSR TONUM
EVAL DAYS1 = NVAL
EVAL NSTR = %TRIML(LDAYS)
EXSR TONUM
EVAL DAYS2 = NVAL
IF NERR = '1'
EVAL MSG = 'Nothing deleted.  The days must be numbers.'
ELSE
EVAL DCNT = 0
 | TIME | | TS
 | SUBDUR | DAYS1:*D | TS
""" + purge('MSGREC', 'OVMSGP', 'MGSTMP', "MGSTAT <> 'N'") + purge('MAILREC', 'OVMAILP', 'MMSTMP', "MMSTAT <> 'N'") + """
* deletion marks of memos that no longer exist are not needed any more
*LOVAL | SETLL | MDELREC
 | READ | MDELREC
DOW NOT %EOF(OVMDELP)
MKEY | CHAIN(N) | MAILREC
IF %FOUND(OVMAILP)
 | UNLOCK | OVMDELP
ELSE
 | DELETE | MDELREC
ENDIF
 | READ | MDELREC
ENDDO
 | TIME | | TS
 | SUBDUR | DAYS2:*D | TS
""" + purge('LOGREC', 'OVLOGP', 'LGSTMP', '') + """
EVAL MSG = %CHAR(DCNT) + ' old item(s) removed.'
""" + log('PURGE', "%CHAR(DCNT) + ' item(s) removed'") + """
ENDIF
ENDIF
""" + INDOFF + """
 | ENDSR
* ---- break message to every display ----
NOTICE | BEGSR
""" + hdr('N', 'OFCNOTICE', 'Enter=Send   F12=Cancel') + """
EVAL NTEXT = *BLANKS
EVAL NMSG = *BLANKS
 | EXFMT | ANOTE
IF *IN03 = *OFF AND *IN12 = *OFF AND NTEXT <> *BLANKS
EVAL QSRC = %TRIML(NTEXT)
EXSR QUOTE
EVAL CMD = 'SNDBRKMSG MSG(''' + QTXT + ''') TOMSGQ(*ALLWS)'
EXSR RUNCMD
IF *IN50 = *ON
EVAL MSG = 'Could not send.  You may need *JOBCTL authority.'
ELSE
EVAL MSG = 'Notice sent to every display.'
""" + log('NOTICE', '%SUBST(NTEXT:1:60)') + """
ENDIF
EVAL *IN50 = *OFF
EVAL CMD = *BLANKS
ENDIF
""" + INDOFF + """
 | ENDSR
""")
# ---------------- OVUSRM ----------------
s = Scr('OVUSRM'); lay_users(s); s.edit('UEDIT', 'E')
s.inp('User ID', 'EUSER', 10, 4, lc=False); s.k('DSPATR(PR)', ' 40')
s.inp('Full name', 'ENAME', 30, 6); s.inp('Department', 'EDEPT', 20, 8); s.inp('Phone', 'EPHON', 20, 10)
s.inp('Administrator (Y/N)', 'EADM', 1, 12, lc=False)
s.t(14, 3, 'For a new user you can also create the OS/400 sign-on:', 'COLOR(BLU)')
s.inp('Create sign-on (Y/N)', 'ECRT', 1, 15, lc=False); s.t(16, 3, 'Password'); s.f('EPWD', 10, 'B', 16, 24, 'DSPATR(ND)')
s.t(16, 37, 'Not shown as you type', 'COLOR(BLU)'); s.save()
prog('OVUSRM', [('OVUSERP', 'U')], 'OVUSRM', listds('U') + [S('KU', 10, kw='DIM(10)'), S('KUID', 10), S('EDMODE', 1), S('ULINE', 80),
  S('ADMT', 5), S('STT', 8), S('NEWID', 10), S('NADM', 5, 0)] +
 DC('COLH', 'Opt  User ID    Name                   Department   Admin Status   Last on') +
 DC('FK1', '2=Change  4=Remove  5=Disable or enable   or cursor on a user and Enter') + DC('FK2', 'F1=Help  F3=Exit  F6=Add a user  F7/F8=Page'),
 "EVAL LAPP = 'USERS'\n" + ADMCHK + listmain('U', 'ULIST', 'OFCUSERS', find=True, deflt='2', keys="""
IF *IN06 = *ON
EVAL EDMODE = 'A'
EXSR EDITU
ITER
ENDIF
""", acts="""
1 | DO | NSHOW | ROW
EVAL OP = %TRIM(UOP(ROW))
IF OP = '2' OR OP = '4' OR OP = '5'
EVAL KUID = KU(ROW)
SELECT
WHEN OP = '2'
EVAL EDMODE = 'C'
EXSR EDITU
WHEN KUID = PGMUSR
EVAL MSG = 'You cannot remove or disable yourself.'
OTHER
* count before the CHAIN, so that reading the file does not disturb the
* lock the CHAIN takes on the user being changed
EXSR CNTADM
KUID | CHAIN | USERREC
IF %FOUND(OVUSERP) AND USADM = 'Y' AND USSTAT = 'A' AND NADM <= 1
 | UNLOCK | OVUSERP
EVAL MSG = %TRIM(KUID) + ' is the last administrator and must stay.'
ELSE
IF %FOUND(OVUSERP)
IF OP = '4'
 | DELETE | USERREC
""" + log('RMVUSER', 'KUID') + """
ELSE
IF USSTAT = 'A'
EVAL USSTAT = 'D'
ELSE
EVAL USSTAT = 'A'
ENDIF
 | UPDATE | USERREC
""" + log('USRSTATUS', "%TRIMR(KUID) + ' is now ' + USSTAT") + """
ENDIF
ENDIF
ENDIF
ENDSL
ENDIF
 | ENDDO
""") + """
EVAL *INLR = *ON
LOAD | BEGSR
EVAL ULNA = *BLANKS
""" + CLRIND + """
EVAL NMATCH = 0
EVAL BASE = PGNO * 10
*LOVAL | SETLL | USERREC
 | READ(N) | USERREC
DOW NOT %EOF(OVUSERP)
EVAL ULINE = USUSER + ' ' + USNAME + ' ' + USDEPT
LCASE:UCASE | XLATE | ULINE | ULINE
IF UNEED = *BLANKS OR %SCAN(%TRIMR(UNEED):ULINE) > 0
EVAL NMATCH = NMATCH + 1
""" + PAGED + """
EVAL ADMT = *BLANKS
IF USADM = 'Y'
EVAL ADMT = 'Yes'
ENDIF
EVAL STT = 'Active'
IF USSTAT = 'D'
EVAL STT = 'Disabled'
ENDIF
 | MOVE | USLAST | WSTMP
EXSR FMTDT
EVAL ULN(ROW) = USUSER + ' ' + %SUBST(USNAME:1:22) + ' ' + %SUBST(USDEPT:1:12) + ' ' + ADMT + ' ' + STT + ' ' + %SUBST(WDT:1:10)
IF USSTAT = 'D'
EVAL *IN(60 + ROW) = *ON
ENDIF
IF USADM = 'Y'
EVAL *IN(70 + ROW) = *ON
ENDIF
EVAL KU(ROW) = USUSER
ENDIF
ENDIF
 | READ(N) | USERREC
ENDDO
""" + SHOWN + """
EVAL TTLW = %CHAR(NMATCH) + ' enrolled'
 | ENDSR
* ---- NADM = how many active administrators there are ----
CNTADM | BEGSR
EVAL NADM = 0
*LOVAL | SETLL | USERREC
 | READ(N) | USERREC
DOW NOT %EOF(OVUSERP)
IF USADM = 'Y' AND USSTAT = 'A'
EVAL NADM = NADM + 1
ENDIF
 | READ(N) | USERREC
ENDDO
 | ENDSR
* ---- add or change a user ----
EDITU | BEGSR
EVAL EUSER = *BLANKS
EVAL ENAME = *BLANKS
EVAL EDEPT = *BLANKS
EVAL EPHON = *BLANKS
EVAL EADM = 'N'
EVAL ECRT = 'N'
EVAL EPWD = *BLANKS
EVAL EMSG = *BLANKS
EVAL *IN40 = *OFF
EVAL HDRID = 'OFCADDUSR'
IF EDMODE = 'C'
EVAL HDRID = 'OFCCHGUSR'
EVAL *IN40 = *ON
KUID | CHAIN(N) | USERREC
EVAL EUSER = USUSER
EVAL ENAME = USNAME
EVAL EDEPT = USDEPT
EVAL EPHON = USPHON
EVAL EADM = USADM
ENDIF
DOW 1 = 1
EXSR HDR
EVAL EHDR = HDRLN
EVAL EFK = 'Enter=Save   F12=Cancel'
 | EXFMT | UEDIT
EVAL EMSG = *BLANKS
IF *IN03 = *ON OR *IN12 = *ON
LEAVE
ENDIF
IF EADM <> 'Y'
EVAL EADM = 'N'
ENDIF
* the board must always keep an administrator: nobody takes away their
* own rights, and the last active administrator keeps them
IF EDMODE = 'C' AND EADM = 'N'
EXSR CNTADM
KUID | CHAIN(N) | USERREC
IF %FOUND(OVUSERP) AND USADM = 'Y'
IF KUID = PGMUSR
EVAL EADM = 'Y'
EVAL EMSG = 'You cannot take away your own administrator rights.'
ITER
ENDIF
IF USSTAT = 'A' AND NADM <= 1
EVAL EADM = 'Y'
EVAL EMSG = %TRIM(KUID) + ' is the last administrator and must stay one.'
ITER
ENDIF
ENDIF
ENDIF
IF EDMODE = 'C'
KUID | CHAIN | USERREC
IF %FOUND(OVUSERP)
EVAL USNAME = %TRIML(ENAME)
EVAL USDEPT = %TRIML(EDEPT)
EVAL USPHON = %TRIML(EPHON)
EVAL USADM = EADM
 | UPDATE | USERREC
EVAL MSG = 'User ' + %TRIM(KUID) + ' changed.'
""" + log('CHGUSER', 'KUID') + """
ENDIF
LEAVE
ENDIF
EVAL NEWID = %TRIML(EUSER)
IF NEWID = *BLANKS OR ENAME = *BLANKS
EVAL EMSG = 'The user ID and the full name are both needed.'
ITER
ENDIF
IF ECRT = 'Y' AND EPWD = *BLANKS
EVAL EMSG = 'Type a password for the new sign-on.'
ITER
ENDIF
NEWID | CHAIN(N) | USERREC
IF %FOUND(OVUSERP)
EVAL EMSG = 'That user is already enrolled.'
ITER
ENDIF
EVAL USUSER = NEWID
EVAL USNAME = %TRIML(ENAME)
EVAL USDEPT = %TRIML(EDEPT)
EVAL USPHON = %TRIML(EPHON)
EVAL USADM = EADM
EVAL USSTAT = 'A'
 | TIME | | USCRT
 | TIME | | USLAST
 | WRITE | USERREC
EVAL MSG = 'User ' + %TRIM(NEWID) + ' enrolled.'
""" + log('ADDUSER', 'NEWID') + """
IF ECRT = 'Y'
EVAL QSRC = USNAME
EXSR QUOTE
EVAL CMD = 'CRTUSRPRF USRPRF(' + %TRIM(NEWID) + ') PASSWORD(' + %TRIM(EPWD) + ') TEXT(''' + QTXT + ''') INLMNU(OFFICE/BBS) LMTCPB(*YES)'
EXSR RUNCMD
IF *IN50 = *ON
EVAL MSG = 'Enrolled, but the sign-on was not created.  Check authority and password rules.'
ELSE
EVAL MSG = 'User ' + %TRIM(NEWID) + ' enrolled and sign-on created.'
""" + log('CRTUSRPRF', 'NEWID') + """
ENDIF
EVAL *IN50 = *OFF
EVAL CMD = *BLANKS
ENDIF
LEAVE
ENDDO
EVAL *IN40 = *OFF
""" + INDOFF + """
 | ENDSR
""")
# ---------------- OVGRPM ----------------
s = Scr('OVGRPM'); lay_groups(s); s.edit('GADD', 'A')
s.inp('Group name', 'AGRP', 10, 4, lc=False); s.inp('User to add', 'AUSR', 10, 6, lc=False); s.t(6, 37, 'F4 shows a list', 'COLOR(BLU)'); s.save()
prog('OVGRPM', [('OVGRPP', 'U'), ('OVUSERP', 'I')], 'OVGRPM', listds('G') + [S('PREVG', 10), S('WNAME', 30), S('KGN', 10, kw='DIM(10)'), S('KGU', 10, kw='DIM(10)'), S('KGRP', 10), S('KMBR', 10)] +
 DC('COLH', 'Opt  Group          Member     Name') + DC('FK1', '4=Remove member') + DC('FK2', 'F1=Help  F3=Exit  F6=Add a member  F7/F8=Page'), """
KEYG | KLIST
 | KFLD | | KGRP
 | KFLD | | KMBR
EVAL LAPP = 'GROUPS'
""" + ADMCHK + """
""" + listmain('G', 'GLIST', 'OFCGROUPS', keys="""
IF *IN06 = *ON
EXSR ADDG
ITER
ENDIF
""", acts="""
1 | DO | NSHOW | ROW
IF %TRIM(GOP(ROW)) = '4'
EVAL KGRP = KGN(ROW)
EVAL KMBR = KGU(ROW)
KEYG | CHAIN | GRPREC
IF %FOUND(OVGRPP)
 | DELETE | GRPREC
ENDIF
ENDIF
 | ENDDO
""") + """
EVAL *INLR = *ON
LOAD | BEGSR
EVAL GLNA = *BLANKS
EVAL PREVG = *BLANKS
EVAL NMATCH = 0
EVAL BASE = PGNO * 10
*LOVAL | SETLL | GRPREC
 | READ(N) | GRPREC
DOW NOT %EOF(OVGRPP)
EVAL NMATCH = NMATCH + 1
""" + PAGED + """
EVAL WNAME = *BLANKS
GRUSER | CHAIN | USERREC
IF %FOUND(OVUSERP)
EVAL WNAME = USNAME
ENDIF
IF GRNAME <> PREVG OR ROW = 1
EVAL GLN(ROW) = GRNAME + ' +-- ' + GRUSER + ' ' + WNAME
ELSE
EVAL GLN(ROW) = '           +-- ' + GRUSER + ' ' + WNAME
ENDIF
EVAL KGN(ROW) = GRNAME
EVAL KGU(ROW) = GRUSER
ENDIF
EVAL PREVG = GRNAME
 | READ(N) | GRPREC
ENDDO
""" + SHOWN + """
EVAL TTLW = %CHAR(NMATCH) + ' group member(s)'
 | ENDSR
ADDG | BEGSR
EVAL AGRP = *BLANKS
EVAL AUSR = *BLANKS
EVAL AMSG = 'Mail or a message sent to the group name goes to every member.'
DOW 1 = 1
""" + hdr('A', 'OFCADDGRP', 'Enter=Add   F4=List users   F12=Cancel') + """
 | EXFMT | GADD
EVAL AMSG = *BLANKS
IF *IN03 = *ON OR *IN12 = *ON
LEAVE
ENDIF
IF *IN04 = *ON
EXSR LOOKUP
IF SELUSR <> *BLANKS
EVAL AUSR = SELUSR
ENDIF
ITER
ENDIF
EVAL KGRP = %TRIML(AGRP)
EVAL KMBR = %TRIML(AUSR)
IF KGRP = *BLANKS OR KMBR = *BLANKS OR KGRP = 'ALL'
EVAL AMSG = 'Type a group name (not ALL) and a user.'
ITER
ENDIF
KMBR | CHAIN | USERREC
IF NOT %FOUND(OVUSERP)
EVAL AMSG = 'That user is not enrolled.  Press F4 for a list.'
ITER
ENDIF
KEYG | CHAIN(N) | GRPREC
IF NOT %FOUND(OVGRPP)
EVAL GRNAME = KGRP
EVAL GRUSER = KMBR
 | WRITE | GRPREC
""" + log('ADDGROUP', "%TRIMR(KGRP) + ' ' + KMBR") + """
ENDIF
EVAL AMSG = %TRIM(KMBR) + ' added to ' + %TRIM(KGRP) + '.  Add another, or F12.'
EVAL AUSR = *BLANKS
ENDDO
""" + INDOFF + """
 | ENDSR
""")
# ---------------- OVLOGV ----------------
s = Scr('OVLOGV'); lay_log(s); s.save()
VLINE = """
 | MOVE | LGSTMP | WSTMP
EXSR FMTDT
EVAL LINE = WDT + ' ' + LGUSER + ' ' + %SUBST(LGAPP:1:9) + ' ' + %SUBST(LGACT:1:9) + ' ' + LGTEXT
EVAL ULINE = LINE
LCASE:UCASE | XLATE | ULINE | ULINE
"""
prog('OVLOGV', [('OVLOGP', 'I'), ('OVUSERP', 'I')], 'OVLOGV', listds('V', 76) + [S('LINE', 100), S('ULINE', 100)] +
 DC('COLH', 'When             User       Area      Action    Details') + DC('FK1', 'Type part of a user, area or action in Find and press Enter') +
 DC('FK2', 'F1=Help  F3=Exit  F7/F8=Page  F9=Print what is listed'), ADMCHK + listmain('V', 'VLIST', 'OFCLOG', find=True, lcol=3, keys="""
IF *IN09 = *ON
EXSR PRINTV
ITER
ENDIF
""") + """
EVAL *INLR = *ON
LOAD | BEGSR
EVAL VLNA = *BLANKS
EVAL NMATCH = 0
EVAL BASE = PGNO * 10
*HIVAL | SETGT | LOGREC
 | READP | LOGREC
DOW NOT %EOF(OVLOGP)
""" + VLINE + """
IF UNEED = *BLANKS OR %SCAN(%TRIMR(UNEED):ULINE) > 0
EVAL NMATCH = NMATCH + 1
""" + PAGED + """
EVAL VLN(ROW) = LINE
ENDIF
ENDIF
 | READP | LOGREC
ENDDO
""" + SHOWN + """
EVAL TTLW = %CHAR(NMATCH) + ' entries, newest first'
 | ENDSR
PRINTV | BEGSR
""" + popen("'5250BBS activity log'") + """
*HIVAL | SETGT | LOGREC
 | READP | LOGREC
DOW NOT %EOF(OVLOGP)
""" + VLINE + """
IF UNEED = *BLANKS OR %SCAN(%TRIMR(UNEED):ULINE) > 0
""" + pl('LINE') + """
ENDIF
 | READP | LOGREC
ENDDO
""" + PCLOSE + """
 | ENDSR
""")
# ---------------- OVSTAT ----------------
LBL = ['Enrolled users', 'Messages', 'Mail memos', 'Notes', 'Conference posts', 'Chat lines', 'Log entries']
s = Scr('OVSTAT'); s.edit('SSTAT', 'S'); s.t(3, 3, 'What is stored in the office', 'DSPATR(HI)')
for i, tx in enumerate(LBL): s.t(5 + i, 3, tx); s.f('SC%d' % (i + 1), 7, 'O', 5 + i, 24); s.f('SB%d' % (i + 1), 40, 'O', 5 + i, 33, 'COLOR(GRN)')
s.t(15, 3, 'Most active users, by log entries', 'DSPATR(HI)')
for i in range(1, 6): s.f('SU%d' % i, 28, 'O', 15 + i, 3); s.f('SV%d' % i, 40, 'O', 15 + i, 33, 'COLOR(YLW)')
s.save()
STF = [('OVUSERP', 'USERREC'), ('OVMSGP', 'MSGREC'), ('OVMAILP', 'MAILREC'), ('OVNOTEP', 'NOTEREC'),
       ('OVPOSTP', 'POSTREC'), ('OVCHATP', 'CHATREC')]
NST = len(LBL)  # counters on the screen: every file in STF plus the log
assert NST == len(STF) + 1
cntall = ''.join("*LOVAL | SETLL | %s\n | READ | %s\nDOW NOT %%EOF(%s)\nEVAL CT(%d) = CT(%d) + 1\n | READ | %s\nENDDO\n" % (r, r, f, i + 1, i + 1, r) for i, (f, r) in enumerate(STF))
prog('OVSTAT', [(f, 'I') for f, r in STF] + [('OVLOGP', 'I')], 'OVSTAT',
 arrds('SCA', 'SC', 7, ['SC%d' % i for i in range(1, NST + 1)]) + arrds('SBA', 'SB', 40, ['SB%d' % i for i in range(1, NST + 1)]) +
 arrds('SUA', 'SU', 28, ['SU%d' % i for i in range(1, 6)]) + arrds('SVA', 'SV', 40, ['SV%d' % i for i in range(1, 6)]) +
 [S('CT', 7, 0, 'DIM(%d)' % NST), S('UN', 10, kw='DIM(50)'), S('UC', 7, 0, 'DIM(50)'), S('NU', 5, 0), S('K', 5, 0), S('MX', 7, 0), S('BL', 5, 0), S('TOPC', 7, 0),
  D('HASHES', 'C', kw="'" + '#' * 30 + "-"), D('', '', kw='#' * 10 + "'")], ADMCHK + """
EVAL CT = 0
EVAL UC = 0
EVAL UN = *BLANKS
EVAL NU = 0
""" + cntall + """
*LOVAL | SETLL | LOGREC
 | READ | LOGREC
DOW NOT %EOF(OVLOGP)
EVAL CT(""" + str(NST) + """) = CT(""" + str(NST) + """) + 1
EVAL K = 0
1 | DO | NU | J
IF UN(J) = LGUSER
EVAL K = J
ENDIF
 | ENDDO
IF K = 0 AND NU < 50
EVAL NU = NU + 1
EVAL UN(NU) = LGUSER
EVAL K = NU
ENDIF
IF K > 0
EVAL UC(K) = UC(K) + 1
ENDIF
 | READ | LOGREC
ENDDO
EVAL MX = 1
1 | DO | """ + str(NST) + """ | I
IF CT(I) > MX
EVAL MX = CT(I)
ENDIF
 | ENDDO
EVAL SBA = *BLANKS
1 | DO | """ + str(NST) + """ | I
EVAL SC(I) = %CHAR(CT(I))
EVAL BL = %DIV(CT(I) * 40:MX)
IF CT(I) > 0 AND BL = 0
EVAL BL = 1
ENDIF
IF BL > 0
EVAL SB(I) = %SUBST(HASHES:1:BL)
ENDIF
 | ENDDO
EVAL SUA = *BLANKS
EVAL SVA = *BLANKS
EVAL TOPC = 0
1 | DO | 5 | I
EVAL K = 0
EVAL MX = 0
1 | DO | NU | J
IF UC(J) > MX
EVAL MX = UC(J)
EVAL K = J
ENDIF
 | ENDDO
IF K > 0
IF TOPC = 0
EVAL TOPC = MX
ENDIF
EVAL SU(I) = UN(K) + ' ' + %CHAR(MX)
EVAL BL = %DIV(MX * 40:TOPC)
IF BL = 0
EVAL BL = 1
ENDIF
EVAL SV(I) = %SUBST(HASHES:1:BL)
EVAL UC(K) = 0
ENDIF
 | ENDDO
""" + hdr('S', 'OFCSTATS', 'Press Enter to go back') + """
EVAL SMSG = *BLANKS
 | EXFMT | SSTAT
EVAL *INLR = *ON
""")
# ---------------- CL ----------------
SRC['OVSYSN.CLLE'] = ["/* OVSYSN - return the system name for the banner */", "PGM        PARM(&N)", "  DCL        VAR(&N) TYPE(*CHAR) LEN(8)", "  RTVNETA    SYSNAME(&N)", "ENDPGM"]
SRC['OFFMNUC.CLLE'] = ["/* OFFMNUC - program behind the GO OFFICE menu */", "PGM        PARM(&MNU &MNULIB &RTNCDE)",
 "  DCL        VAR(&MNU)    TYPE(*CHAR) LEN(10)", "  DCL        VAR(&MNULIB) TYPE(*CHAR) LEN(10)", "  DCL        VAR(&RTNCDE) TYPE(*CHAR) LEN(2)",
 "  ADDLIBLE   LIB(OFFICE)", "  MONMSG     MSGID(CPF0000)", "  CALL       PGM(OFFICE/OFFMENU)", "  MONMSG     MSGID(CPF0000)",
 "  CHGVAR     VAR(&RTNCDE) VALUE(X'FFFF')", "ENDPGM"]
PFS = ['OVUSERP', 'OVLOGP', 'OVGRPP', 'OVMSGP', 'OVMAILP', 'OVNOTEP', 'OVCHATP',
       'OVCONFP', 'OVTOPP', 'OVPOSTP', 'OVPSTLP', 'OVVOTEP', 'OVKARMP', 'OVONLP', 'OVMDELP', 'OVKGIVP']
DSP = ['OFFMNU', 'OVUSRL', 'OVMSGS', 'OVMAIL', 'OVNOTE', 'OVADM', 'OVUSRM', 'OVGRPM', 'OVLOGV', 'OVSTAT', 'OVFIND', 'OVCHAT',
       'OVCONF', 'OVTOPC', 'OVPOST']
PG = ['OVLOG', 'OVPRT', 'OVUSRL', 'OFFMENU', 'OVMSGS', 'OVMAIL', 'OVNOTE', 'OVADM', 'OVUSRM', 'OVGRPM', 'OVLOGV', 'OVSTAT', 'OVFIND', 'OVCHAT',
      'OVCONF', 'OVTOPC', 'OVPOST']
# The calendar, documents, spreadsheets, games, the office cat, tasks and
# the phone book were removed.  Their programs and screen files are deleted
# from an older installation; their data files (OVCALP, OVPREFP, OVCAUTP,
# OVROOMP, OVHOLP, OVDOCP, OVDOCLP, OVSHTP, OVSHCP, OVCATP, OVSCORP, OVTASKP
# and OVPHONP) are left alone, so nothing anyone stored is lost.
OLDCAL = ['OVCAL', 'OVREMD', 'OVROOM', 'OVCAUT', 'OVHOLI', 'OVCSRC', 'OVMEET', 'OVDOC', 'OVSHEET', 'OVCAT', 'OVGAME',
          'OVTASK', 'OVPHON']
B = ["/* BLDBBS - build 5250BBS (RPG IV).  Re-runnable.                   */",
 "/* It carries on past a failed compile and lists every failure.      */", "PGM", "",
 "  DCL        VAR(&FAIL) TYPE(*CHAR) LEN(400)", "  DCL        VAR(&MSG) TYPE(*CHAR) LEN(500)", "  DCL        VAR(&INUSE) TYPE(*CHAR) LEN(1)", "",
 "  CRTLIB     LIB(OFFICE)", "  MONMSG     MSGID(CPF0000)", "  ADDLIBLE   LIB(OFFICE)", "  MONMSG     MSGID(CPF0000)",
 "  CRTSRCPF   FILE(OFFICE/QDDSSRC) RCDLEN(92)", "  MONMSG     MSGID(CPF0000)",
 "  CRTSRCPF   FILE(OFFICE/QRPGLESRC) RCDLEN(112)", "  MONMSG     MSGID(CPF0000)", ""]
def cp(stmf, srcf, mbr):
    B.extend(["  CPYFRMSTMF FROMSTMF('/home/office/%s') +" % stmf, "               TOMBR('/QSYS.LIB/OFFICE.LIB/%s.FILE/%s.MBR') +" % (srcf, mbr),
              "               MBROPT(*REPLACE)", "  MONMSG     MSGID(CPF0000) EXEC(CHGVAR VAR(&FAIL) +", "               VALUE(&FAIL *BCAT '%s'))" % stmf])
MON = lambda n: ["  MONMSG     MSGID(CPF0000 RNS0000 MCH0000) EXEC(CHGVAR VAR(&FAIL) +", "               VALUE(&FAIL *BCAT '%s'))" % n]
for n in PFS + DSP + ['OVPRTF']: cp(n + '.DDS', 'QDDSSRC', n)
for n in ['OVSYSN', 'OFFMNUC']: cp(n + '.CLLE', 'QCLSRC', n)
for n in PG: cp(n + '.RPGLE', 'QRPGLESRC', n)
B += ["", "  /* The data layout changed in version 3.  The first build of this   */", "  /* version replaces the old (empty) data files; later builds keep   */",
      "  /* every data file, so rebuilding never loses anything.             */",
      "  CHKOBJ     OBJ(OFFICE/OVDBV3) OBJTYPE(*DTAARA)", "  MONMSG     MSGID(CPF9801) EXEC(DO)"]
for n in PFS: B += ["    DLTF       FILE(OFFICE/%s)" % n, "    MONMSG     MSGID(CPF0000)"]
B += ["    CRTDTAARA  DTAARA(OFFICE/OVDBV3) TYPE(*CHAR) LEN(10) VALUE('V3')", "  ENDDO", ""]
for n in PFS:
    B += ["  CHKOBJ     OBJ(OFFICE/%s) OBJTYPE(*FILE)" % n, "  MONMSG     MSGID(CPF9801) EXEC(DO)",
          "    CRTPF      FILE(OFFICE/%s) SRCFILE(OFFICE/QDDSSRC) SRCMBR(%s)" % (n, n)] + ['  ' + x for x in MON(n)] + ["  ENDDO"]
B += ["", "  /* removed apps: stop the reminder job, drop their programs     */",
      "  ENDJOB     JOB(OVREMIND) OPTION(*IMMED)", "  MONMSG     MSGID(CPF0000)",
      "  /* the build script used to be called BLDOFF                   */",
      "  DLTPGM     PGM(OFFICE/BLDOFF)", "  MONMSG     MSGID(CPF0000)"]
for n in OLDCAL:
    B += ["  DLTPGM     PGM(OFFICE/%s)" % n, "  MONMSG     MSGID(CPF0000)"]
    if n != 'OVREMD': B += ["  DLTF       FILE(OFFICE/%s)" % n, "  MONMSG     MSGID(CPF0000)"]
B += [""]
for n in DSP:
    B += ["  /* a screen file that someone has open cannot be replaced */",
          "  CHGVAR     VAR(&INUSE) VALUE('0')",
          "  ALCOBJ     OBJ((OFFICE/%s *FILE *EXCL)) WAIT(0)" % n,
          "  MONMSG     MSGID(CPF1002) EXEC(CHGVAR VAR(&INUSE) VALUE('1'))",
          "  MONMSG     MSGID(CPF0000)",
          "  IF         COND(&INUSE *EQ '1') THEN(CHGVAR VAR(&FAIL) +",
          "               VALUE(&FAIL *BCAT '%s(IN-USE)'))" % n,
          "  DLCOBJ     OBJ((OFFICE/%s *FILE *EXCL))" % n,
          "  MONMSG     MSGID(CPF0000)",
          "  IF         COND(&INUSE *EQ '1') THEN(GOTO CMDLBL(S%s))" % n]
    B += ["  CRTDSPF    FILE(OFFICE/%s) SRCFILE(OFFICE/QDDSSRC) SRCMBR(%s)" % (n, n) + (' +' if n == 'OVCHAT' else '')]
    # with CHATAUTO OVCHAT's READ waits two seconds (WAITRCD) so the chat can
    # refresh itself; without it the READ waits for a key (*NOMAX, never the
    # default *IMMED, which would make the chat loop without pausing)
    if n == 'OVCHAT': B += ["               WAITRCD(%s) DFRWRT(*NO) RSTDSP(*YES)" % ('2' if CHATAUTO else '*NOMAX')]
    B += MON(n + ' screens') + [" S%s:" % n + ' ' * (11 - len(n)) + "CHGVAR     VAR(&INUSE) VALUE('0')"]
B += ["  CRTPRTF    FILE(OFFICE/OVPRTF) SRCFILE(OFFICE/QDDSSRC) SRCMBR(OVPRTF)"] + MON('OVPRTF') + [""]
for n in ['OVSYSN', 'OFFMNUC']: B += ["  CRTBNDCL   PGM(OFFICE/%s) SRCFILE(OFFICE/QCLSRC) SRCMBR(%s)" % (n, n)] + MON(n)
for n in PG: B += ["  CRTBNDRPG  PGM(OFFICE/%s) SRCFILE(OFFICE/QRPGLESRC) SRCMBR(%s)" % (n, n)] + MON(n)
B += ["", "  GRTOBJAUT  OBJ(OFFICE/*ALL) OBJTYPE(*ALL) USER(*PUBLIC) AUT(*CHANGE)", "  MONMSG     MSGID(CPF0000)",
 "  /* GO OFFICE/BBS opens the board; OFFICE/OFFICE is kept so that */",
 "  /* sign-ons that already start on it keep working                 */",
 "  DLTMNU     MENU(OFFICE/BBS)", "  MONMSG     MSGID(CPF0000)", "  CRTMNU     MENU(OFFICE/BBS) TYPE(*PGM) PGM(OFFICE/OFFMNUC)",
 "  MONMSG     MSGID(CPF0000) EXEC(CHGVAR VAR(&FAIL) +", "               VALUE(&FAIL *BCAT 'BBS menu'))",
 "  DLTMNU     MENU(OFFICE/OFFICE)", "  MONMSG     MSGID(CPF0000)", "  CRTMNU     MENU(OFFICE/OFFICE) TYPE(*PGM) PGM(OFFICE/OFFMNUC)",
 "  MONMSG     MSGID(CPF0000) EXEC(CHGVAR VAR(&FAIL) +", "               VALUE(&FAIL *BCAT 'OFFICE menu'))", "",
 "  IF         COND(&FAIL *EQ ' ') THEN(CHGVAR VAR(&MSG) +", "               VALUE('5250BBS built.  Type GO OFFICE/BBS'))",
 "  ELSE       CMD(CHGVAR VAR(&MSG) VALUE('Build FAILED for:' *BCAT &FAIL))",
 "  SNDPGMMSG  MSG(&MSG) MSGTYPE(*COMP)", "", "ENDPGM"]
SRC['BLDBBS.CLLE'] = B
