def printall(name, title, setll, read, pfn, pre, expr):
    return name + " | BEGSR\n" + popen(title) + setll + "\n" + read + "\nDOW NOT %EOF(" + pfn + ")\n" + pre + pl(expr) + read + "\nENDDO\n" + PCLOSE + " | ENDSR\n"
def delmsg(word): return "IF DCNT > 0\nEVAL MSG = %CHAR(DCNT) + ' " + word + " deleted.'\n" + log('DELETE', "%CHAR(DCNT) + ' " + word + "'") + "ENDIF\n"
KEY1 = "KEY1 | KLIST\n | KFLD | | KUSER\n | KFLD | | KSTMP\n"
# ---------------- OVNOTE ----------------
s = Scr('OVNOTE'); lay_notes(s); s.edit('NEDIT', 'E')
s.t(4, 3, 'Type your note, then press Enter.', 'COLOR(BLU)'); s.f('ENOTE', 72, 'B', 6, 3, 'CHECK(LC)', 'DSPATR(UL)'); s.save()
prog('OVNOTE', [('OVNOTEP', 'U')], 'OVNOTE', listds('N', 66) + [S('LINE', 70), S('ULINE', 70), S('EDMODE', 1)] +
 DC('COLH', 'Opt  When              Note') + DC('FK1', 'Put the cursor on a note and press Enter to change it.') +
 DC('FK2', 'F1=Help  F3=Exit  F6=Add  F7/F8=Page  F9=Print'), KEY1 + "EVAL LAPP = 'NOTES'\n" +
 listmain('N', 'NLIST', 'OFCNOTE', find=True, deflt='2', r0=7, lcol=9, keys="""
IF *IN06 = *ON
EVAL EDMODE = 'A'
EXSR EDITN
EVAL PGNO = 0
ITER
ENDIF
IF *IN09 = *ON
EXSR PRINTN
ITER
ENDIF
""", acts="""
EVAL DCNT = 0
1 | DO | NSHOW | ROW
EVAL OP = %TRIM(NOP(ROW))
IF OP = '2' OR OP = '4'
EVAL KSTMP = KS(ROW)
IF OP = '2'
EVAL EDMODE = 'C'
EXSR EDITN
ELSE
KEY1 | CHAIN | NOTEREC
IF %FOUND(OVNOTEP)
 | DELETE | NOTEREC
EVAL DCNT = DCNT + 1
ENDIF
ENDIF
ENDIF
 | ENDDO
""" + delmsg('note(s)')) + """
EVAL *INLR = *ON
LOAD | BEGSR
EVAL NLNA = *BLANKS
EVAL NMATCH = 0
EVAL BASE = PGNO * 10
KUSER | SETLL | NOTEREC
KUSER | READE(N) | NOTEREC
DOW NOT %EOF(OVNOTEP)
 | MOVE | NTSTMP | WSTMP
EXSR FMTDT
EVAL LINE = WDT + '  ' + NTTEXT
EVAL ULINE = LINE
LCASE:UCASE | XLATE | ULINE | ULINE
IF UNEED = *BLANKS OR %SCAN(%TRIMR(UNEED):ULINE) > 0
EVAL NMATCH = NMATCH + 1
""" + PAGED + """
EVAL NLN(ROW) = LINE
EVAL KS(ROW) = NTSTMP
ENDIF
ENDIF
KUSER | READE(N) | NOTEREC
ENDDO
""" + SHOWN + """
EVAL TTLW = %CHAR(NMATCH) + ' note(s)'
 | ENDSR
EDITN | BEGSR
EVAL ENOTE = *BLANKS
IF EDMODE = 'C'
KEY1 | CHAIN(N) | NOTEREC
IF %FOUND(OVNOTEP)
EVAL ENOTE = NTTEXT
ENDIF
ENDIF
""" + hdr('E', 'OFCWRTNOTE', 'Enter=Save   F12=Cancel') + """
EVAL EMSG = *BLANKS
 | EXFMT | NEDIT
IF *IN03 = *OFF AND *IN12 = *OFF AND ENOTE <> *BLANKS
IF EDMODE = 'C'
KEY1 | CHAIN | NOTEREC
ENDIF
IF EDMODE = 'C' AND %FOUND(OVNOTEP)
EVAL NTTEXT = %TRIML(ENOTE)
 | UPDATE | NOTEREC
ELSE
EVAL NTUSER = PGMUSR
EXSR NEWTS
EVAL NTSTMP = TS
EVAL NTTEXT = %TRIML(ENOTE)
 | WRITE | NOTEREC
ENDIF
ENDIF
""" + INDOFF + """
 | ENDSR
""" + printall('PRINTN', "'Notes for ' + PGMUSR", 'KUSER | SETLL | NOTEREC', 'KUSER | READE(N) | NOTEREC', 'OVNOTEP',
   " | MOVE | NTSTMP | WSTMP\nEXSR FMTDT\n", "WDT + '  ' + NTTEXT"))
