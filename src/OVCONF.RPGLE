     H DFTACTGRP(*YES)
      * OVCONF - 5250BBS
     FOVCONFP   UF A E           K DISK
     FOVTOPP    UF A E           K DISK
     FOVPOSTP   UF A E           K DISK
     FOVPSTLP   UF A E           K DISK
     FOVVOTEP   UF A E           K DISK
     FOVKGIVP   UF A E           K DISK
     FOVUSERP   IF   E           K DISK
     FOVCONF    CF   E             WORKSTN INFDS(DSPINF)
     DPSDS            SDS
     D PGMUSR                254    263
     DDSPINF           DS
     D DSPSTS            *STATUS
     D CSRLOC                370    371B 0
     DHTS              S               Z
     DHSTMP            S             26A
     DHW8              S              8A
     DHN8              S              8  0
     DHDT              S             10A
     DHDRID            S             10A
     DHDRLN            S             78A
     DSYSNAM           S              8A
     DWNODE            S             20A
     DNLEN             S              5  0
     DTS               S               Z
     DWSTMP            S             26A
     DWDT              S             16A
     DI                S              5  0
     DJ                S              5  0
     DROW              S              5  0
     DMSG              S             74A
     DCMD              S            300A
     DCMDLEN           S             15  5 INZ(300)
     DQSRC             S            100A
     DQTXT             S            200A   VARYING
     DQLEN             S              5  0
     DKS               S               Z   DIM(20)
     DKSTMP            S               Z
     DKUSER            S             10A
     DPGNO             S              5  0
     DBASE             S              5  0
     DNMATCH           S              5  0
     DNSHOW            S              5  0
     DDCNT             S              5  0
     DOP               S              2A
     DCSRROW           S              5  0
     DCSRCOL           S              5  0
     DCSRSEL           S              5  0
     DANYOP            S              5  0
     DSEQ              S              5  0
     DLAPP             S             10A
     DLACT             S             10A
     DLTXT             S             60A
     DPACT             S              1A
     DPTXT             S            100A
     DSELUSR           S             10A
     DUNEED            S             30A
     DTTLW             S             50A
     DW8               S              8A
     DN8               S              8  0
     DDUE              S             10A
     DDLEN             S              5  0
     DP1               S              5  0
     DP2               S              5  0
     DMM               S              5  0
     DDD               S              5  0
     DYY               S              5  0
     DDUEVAL           S              8  0
     DNSTR             S              6A
     DNVAL             S              9  0
     DNERR             S              1A
     DCH               S              1A
     DPOS              S              5  0
     DLCASE            C                   'abcdefghijklmnopqrstuvwxyz'
     DUCASE            C                   'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
     D                 DS
     DCLNA                         1080A
     D CLN                           72A   DIM(15) OVERLAY(CLNA)
     D CLN01                         72A   OVERLAY(CLNA:1)
     D CLN02                         72A   OVERLAY(CLNA:73)
     D CLN03                         72A   OVERLAY(CLNA:145)
     D CLN04                         72A   OVERLAY(CLNA:217)
     D CLN05                         72A   OVERLAY(CLNA:289)
     D CLN06                         72A   OVERLAY(CLNA:361)
     D CLN07                         72A   OVERLAY(CLNA:433)
     D CLN08                         72A   OVERLAY(CLNA:505)
     D CLN09                         72A   OVERLAY(CLNA:577)
     D CLN10                         72A   OVERLAY(CLNA:649)
     D CLN11                         72A   OVERLAY(CLNA:721)
     D CLN12                         72A   OVERLAY(CLNA:793)
     D CLN13                         72A   OVERLAY(CLNA:865)
     D CLN14                         72A   OVERLAY(CLNA:937)
     D CLN15                         72A   OVERLAY(CLNA:1009)
     D                 DS
     DCOPA                           30A
     D COP                            2A   DIM(15) OVERLAY(COPA)
     D COP01                          2A   OVERLAY(COPA:1)
     D COP02                          2A   OVERLAY(COPA:3)
     D COP03                          2A   OVERLAY(COPA:5)
     D COP04                          2A   OVERLAY(COPA:7)
     D COP05                          2A   OVERLAY(COPA:9)
     D COP06                          2A   OVERLAY(COPA:11)
     D COP07                          2A   OVERLAY(COPA:13)
     D COP08                          2A   OVERLAY(COPA:15)
     D COP09                          2A   OVERLAY(COPA:17)
     D COP10                          2A   OVERLAY(COPA:19)
     D COP11                          2A   OVERLAY(COPA:21)
     D COP12                          2A   OVERLAY(COPA:23)
     D COP13                          2A   OVERLAY(COPA:25)
     D COP14                          2A   OVERLAY(COPA:27)
     D COP15                          2A   OVERLAY(COPA:29)
     DKC               S              5  0 DIM(15)
     DKCONF            S              5  0
     DNEWID            S              5  0
     DTRIES            S              5  0
     DW5               S              5A
     DISADM            S              1A
     DFK1              S             78A
     DFK2              S             78A
     DCOLH             C                   'Opt Conference               A-
     D                                     bout                         T-
     D                                     opic Last post'
     C                   EVAL      LAPP = 'CONFER'
     C                   EVAL      ISADM = 'N'
     C     PGMUSR        CHAIN     USERREC
     C                   IF        %FOUND(OVUSERP)
     C                   EVAL      ISADM = USADM
     C                   ENDIF
     C                   EVAL      FK1 = '5=Open   or put the cursor on ' +
     C                             'a conference and press Enter'
     C                   EVAL      FK2 = 'F1=Help  F3=Exit  F5=Refresh  ' +
     C                             'F7/F8=Page'
     C                   EVAL      CINF = 'Pick a conference to read its ' +
     C                             'topics and join in.'
     C                   IF        ISADM = 'Y'
     C                   EVAL      FK1 = '2=Change  4=Delete  5=Open   o' +
     C                             'r the cursor on a conference a' + 'nd Enter'
     C                   EVAL      FK2 = 'F1=Help  F3=Exit  F5=Refresh  ' +
     C                             'F6=Add a conference  F7/F8=Pag' + 'e'
     C                   EVAL      CINF = 'As an administrator you can ad' +
     C                             'd, change and delete conferenc' + 'es.'
     C                   ENDIF
     C                   DOW       *IN03 = *OFF AND *IN12 = *OFF
     C                   EXSR      LOAD
     C                   IF        PGNO > 0 AND BASE >= NMATCH
     C                   EVAL      PGNO = 0
     C                   EXSR      LOAD
     C                   ENDIF
     C                   EVAL      HDRID = 'BBSCONF'
     C                   EXSR      HDR
     C                   EVAL      CHDR = HDRLN
     C                   EVAL      CTTL = TTLW
     C                   EVAL      CCOL = COLH
     C                   EVAL      CMSG = MSG
     C                   EVAL      CFK1 = FK1
     C                   EVAL      CFK2 = FK2
     C                   EVAL      MSG = *BLANKS
     C                   EXFMT     CFLIST
     C                   EXSR      CSR
     C                   EVAL      CSRSEL = CSRROW - 4
     C                   IF        CSRSEL < 1 OR CSRSEL > NSHOW OR CSRCOL < 7
     C                   EVAL      CSRSEL = 0
     C                   ENDIF
     C                   IF        *IN03 = *ON OR *IN12 = *ON
     C                   LEAVE
     C                   ENDIF
     C                   IF        *IN05 = *ON
     C                   ITER
     C                   ENDIF
     C                   IF        *IN06 = *ON
     C                   IF        ISADM = 'Y'
     C                   EXSR      ADDCNF
     C                   ELSE
     C                   EVAL      MSG = 'Only administrators can add co' +
     C                             'nferences.'
     C                   ENDIF
     C                   ITER
     C                   ENDIF
     C                   IF        *IN07 = *ON
     C                   IF        PGNO > 0
     C                   EVAL      PGNO = PGNO - 1
     C                   ENDIF
     C                   ITER
     C                   ENDIF
     C                   IF        *IN08 = *ON
     C                   IF        BASE + 15 < NMATCH
     C                   EVAL      PGNO = PGNO + 1
     C                   ENDIF
     C                   ITER
     C                   ENDIF
     C                   EVAL      ANYOP = 0
     C     1             DO        NSHOW         ROW
     C                   IF        COP(ROW) <> *BLANKS
     C                   EVAL      ANYOP = 1
     C                   ENDIF
     C                   ENDDO
     C                   IF        ANYOP = 0 AND CSRSEL > 0
     C                   EVAL      COP(CSRSEL) = '5'
     C                   ENDIF
     C                   EVAL      DCNT = 0
     C     1             DO        NSHOW         ROW
     C                   EVAL      OP = %TRIM(COP(ROW))
     C                   IF        OP <> *BLANKS
     C                   EVAL      KCONF = KC(ROW)
     C                   SELECT
     C                   WHEN      OP = '5'
     C                   CALL      'OVTOPC'                             50
     C                   PARM                    KCONF
     C                   EVAL      *IN50 = *OFF
     C                   WHEN      (OP = '2' OR OP = '4') AND ISADM <> 'Y'
     C                   EVAL      MSG = 'Only administrators can change' +
     C                             ' or delete conferences.'
     C                   WHEN      OP = '2'
     C                   EXSR      CHGCNF
     C                   WHEN      OP = '4'
     C                   EXSR      DELCNF
     C                   OTHER
     C                   EVAL      MSG = 'That option is not one of the ' +
     C                             'choices.'
     C                   ENDSL
     C                   ENDIF
     C                   ENDDO
     C                   IF        DCNT > 0
     C                   EVAL      MSG = %CHAR(DCNT) + ' conference(s) deleted.'
     C                   EVAL      LACT = 'DELETE'
     C                   EVAL      LTXT = %CHAR(DCNT) + ' conference(s)'
     C                   EXSR      LOGIT
     C                   ENDIF
     C                   ENDDO
     C                   EVAL      *INLR = *ON
      * ---- one page of conferences, in the order they were added ----
     C     LOAD          BEGSR
     C                   EVAL      CLNA = *BLANKS
     C                   EVAL      NMATCH = 0
     C                   EVAL      BASE = PGNO * 15
     C     *LOVAL        SETLL     CONFREC
     C                   READ(N)   CONFREC
     C                   DOW       NOT %EOF(OVCONFP)
     C                   EVAL      NMATCH = NMATCH + 1
     C                   IF        NMATCH > BASE AND NMATCH <= BASE + 15
     C                   EVAL      ROW = NMATCH - BASE
     C                   MOVE      CFLAST        WSTMP
     C                   EXSR      FMTDT
     C                   EVAL      W5 = %CHAR(CFNTOP)
     C                   EVAL      CLN(ROW) = %SUBST(CFNAME:1:24) + ' ' +
     C                             %SUBST(CFDESC:1:29) + ' ' + W5 + ' ' +
     C                             %SUBST(WDT:1:10)
     C                   EVAL      KC(ROW) = CFID
     C                   ENDIF
     C                   READ(N)   CONFREC
     C                   ENDDO
     C                   EVAL      NSHOW = NMATCH - BASE
     C                   IF        NSHOW > 15
     C                   EVAL      NSHOW = 15
     C                   ENDIF
     C                   IF        NSHOW < 0
     C                   EVAL      NSHOW = 0
     C                   ENDIF
     C                   EVAL      TTLW = %CHAR(NMATCH) + ' conference(s)'
     C                   IF        NMATCH = 0
     C                   EVAL      TTLW = 'There are no conferences yet.'
     C                   ENDIF
     C                   ENDSR
      * ---- add a conference: the number is one more than the highest ----
     C     ADDCNF        BEGSR
     C                   EVAL      ENAME = *BLANKS
     C                   EVAL      EDESC = *BLANKS
     C                   EVAL      EMSG = 'Name the conference and say wh' +
     C                             'at it is about.'
     C                   DOW       1 = 1
     C                   EVAL      HDRID = 'BBSCONFADD'
     C                   EXSR      HDR
     C                   EVAL      EHDR = HDRLN
     C                   EVAL      EFK = 'F1=Help   Enter=Add   F12=Cancel'
     C                   EXFMT     CFEDIT
     C                   EVAL      EMSG = *BLANKS
     C                   IF        *IN03 = *ON OR *IN12 = *ON
     C                   LEAVE
     C                   ENDIF
     C                   IF        ENAME = *BLANKS
     C                   EVAL      EMSG = 'A conference needs a name.'
     C                   ITER
     C                   ENDIF
      * the file is UNIQUE: if someone else took the number just now, the
      * WRITE fails (indicator 50) and the next number is tried
     C                   EVAL      TRIES = 0
     C                   EVAL      *IN50 = *ON
     C                   DOW       *IN50 = *ON AND TRIES < 5
     C                   EVAL      TRIES = TRIES + 1
     C                   EVAL      *IN50 = *OFF
     C                   EVAL      NEWID = 1
     C     *HIVAL        SETGT     CONFREC
     C                   READP(N)  CONFREC
     C                   IF        NOT %EOF(OVCONFP)
     C                   EVAL      NEWID = CFID + 1
     C                   ENDIF
     C                   EVAL      CFID = NEWID
     C                   EVAL      CFNAME = %TRIML(ENAME)
     C                   EVAL      CFDESC = %TRIML(EDESC)
     C                   EVAL      CFBY = PGMUSR
     C                   TIME                    CFSTMP
     C                   EVAL      CFLAST = CFSTMP
     C                   EVAL      CFNTOP = 0
     C                   WRITE     CONFREC                              50
     C                   ENDDO
     C                   IF        *IN50 = *ON
     C                   EVAL      *IN50 = *OFF
     C                   EVAL      EMSG = 'The conference could not be ad' +
     C                             'ded.  Please try again.'
     C                   ITER
     C                   ENDIF
     C                   EVAL      MSG = 'Conference ' + %TRIM(CFNAME) +
     C                             ' added.'
     C                   EVAL      LACT = 'ADDCONF'
     C                   EVAL      LTXT = CFNAME
     C                   EXSR      LOGIT
     C                   LEAVE
     C                   ENDDO
     C                   EVAL      *IN03 = *OFF
     C                   EVAL      *IN12 = *OFF
     C                   ENDSR
     C     CHGCNF        BEGSR
     C     KCONF         CHAIN(N)  CONFREC
     C                   IF        %FOUND(OVCONFP)
     C                   EVAL      ENAME = CFNAME
     C                   EVAL      EDESC = CFDESC
     C                   EVAL      EMSG = 'Change the name or the descrip' +
     C                             'tion and press Enter.'
     C                   DOW       1 = 1
     C                   EVAL      HDRID = 'BBSCONFCHG'
     C                   EXSR      HDR
     C                   EVAL      EHDR = HDRLN
     C                   EVAL      EFK = 'F1=Help   Enter=Save   F12=Cancel'
     C                   EXFMT     CFEDIT
     C                   EVAL      EMSG = *BLANKS
     C                   IF        *IN03 = *ON OR *IN12 = *ON
     C                   LEAVE
     C                   ENDIF
     C                   IF        ENAME = *BLANKS
     C                   EVAL      EMSG = 'A conference needs a name.'
     C                   ITER
     C                   ENDIF
     C     KCONF         CHAIN     CONFREC
     C                   IF        %FOUND(OVCONFP)
     C                   EVAL      CFNAME = %TRIML(ENAME)
     C                   EVAL      CFDESC = %TRIML(EDESC)
     C                   UPDATE    CONFREC
     C                   EVAL      MSG = 'Conference ' + %TRIM(CFNAME) +
     C                             ' saved.'
     C                   EVAL      LACT = 'CHGCONF'
     C                   EVAL      LTXT = CFNAME
     C                   EXSR      LOGIT
     C                   ENDIF
     C                   LEAVE
     C                   ENDDO
     C                   ENDIF
     C                   EVAL      *IN03 = *OFF
     C                   EVAL      *IN12 = *OFF
     C                   ENDSR
      * ---- delete a conference and everything in it, after YES ----
     C     DELCNF        BEGSR
     C     KCONF         CHAIN(N)  CONFREC
     C                   IF        %FOUND(OVCONFP)
     C                   EVAL      XNAME = CFNAME
     C                   EVAL      XYES = *BLANKS
     C                   EVAL      XMSG = *BLANKS
     C                   EVAL      HDRID = 'BBSCONFDEL'
     C                   EXSR      HDR
     C                   EVAL      XHDR = HDRLN
     C                   EVAL      XFK = 'F1=Help   Enter=Delete   F12=K' +
     C                             'eep it'
     C                   EXFMT     CFDEL
     C                   IF        *IN03 = *OFF AND *IN12 = *OFF AND XYES =
     C                             'YES'
     C     KCONF         CHAIN     CONFREC
     C                   IF        %FOUND(OVCONFP)
     C                   DELETE    CONFREC
     C                   EVAL      DCNT = DCNT + 1
     C     KCONF         SETLL     TOPREC
     C     KCONF         READE     TOPREC
     C                   DOW       NOT %EOF(OVTOPP)
     C                   DELETE    TOPREC
     C     KCONF         READE     TOPREC
     C                   ENDDO
     C     KCONF         SETLL     POSTREC
     C     KCONF         READE     POSTREC
     C                   DOW       NOT %EOF(OVPOSTP)
     C                   DELETE    POSTREC
     C     KCONF         READE     POSTREC
     C                   ENDDO
     C     KCONF         SETLL     PSTLREC
     C     KCONF         READE     PSTLREC
     C                   DOW       NOT %EOF(OVPSTLP)
     C                   DELETE    PSTLREC
     C     KCONF         READE     PSTLREC
     C                   ENDDO
     C     KCONF         SETLL     VOTEREC
     C     KCONF         READE     VOTEREC
     C                   DOW       NOT %EOF(OVVOTEP)
     C                   DELETE    VOTEREC
     C     KCONF         READE     VOTEREC
     C                   ENDDO
     C     *LOVAL        SETLL     KGIVREC
     C                   READ      KGIVREC
     C                   DOW       NOT %EOF(OVKGIVP)
     C                   IF        KGCONF = KCONF
     C                   DELETE    KGIVREC
     C                   ELSE
     C                   UNLOCK    OVKGIVP
     C                   ENDIF
     C                   READ      KGIVREC
     C                   ENDDO
     C                   EVAL      LACT = 'DELCONF'
     C                   EVAL      LTXT = XNAME
     C                   EXSR      LOGIT
     C                   ENDIF
     C                   ENDIF
     C                   ENDIF
     C                   EVAL      *IN03 = *OFF
     C                   EVAL      *IN12 = *OFF
     C                   ENDSR
      * ---- shared routines ----
     C     *INZSR        BEGSR
     C                   CALL      'OVSYSN'                             50
     C                   PARM                    SYSNAM
     C                   IF        *IN50 = *ON OR SYSNAM = *BLANKS
     C                   EVAL      SYSNAM = 'AS400'
     C                   ENDIF
     C                   EVAL      *IN50 = *OFF
     C                   EVAL      KUSER = PGMUSR
     C                   ENDSR
     C     HDR           BEGSR
     C                   TIME                    HTS
     C                   MOVE      HTS           HSTMP
     C                   EVAL      HW8 = %SUBST(HSTMP:1:4) + %SUBST(HSTMP:6:2) +
     C                             %SUBST(HSTMP:9:2)
     C                   MOVE      HW8           HN8
     C                   EVAL      HDT = %CHAR(%DIV(%REM(HN8:10000):100)) + '/'
     C                             + %CHAR(%REM(HN8:100)) + '/' +
     C                             %SUBST(HSTMP:1:4)
     C                   EVAL      HDRLN = *BLANKS
     C                   EVAL      %SUBST(HDRLN:2:10) = HDRID
     C                   EVAL      %SUBST(HDRLN:37:7) = '5250BBS'
     C                   EVAL      NLEN = %LEN(%TRIMR(HDT))
     C                   EVAL      %SUBST(HDRLN:79-NLEN:NLEN) = %TRIMR(HDT)
     C                   ENDSR
     C     FMTDT         BEGSR
     C                   EVAL      WDT = %SUBST(WSTMP:6:2) + '/' +
     C                             %SUBST(WSTMP:9:2) + '/' + %SUBST(WSTMP:1:4) +
     C                             ' ' + %SUBST(WSTMP:12:2) + ':' +
     C                             %SUBST(WSTMP:15:2)
     C                   ENDSR
     C     CSR           BEGSR
     C                   EVAL      CSRROW = %DIV(CSRLOC:256)
     C                   EVAL      CSRCOL = %REM(CSRLOC:256)
     C                   ENDSR
     C     NEWTS         BEGSR
     C                   TIME                    TS
      * SEQ adds a few milliseconds so that two stamps in a row differ; it
      * starts again at 1 so stamps never drift far ahead of the clock
     C                   EVAL      SEQ = SEQ + 1
     C                   IF        SEQ > 999
     C                   EVAL      SEQ = 1
     C                   ENDIF
     C                   ADDDUR    SEQ:*MS       TS
     C                   ENDSR
     C     RUNCMD        BEGSR
     C                   CALL      'QCMDEXC'                            50
     C                   PARM                    CMD
     C                   PARM                    CMDLEN
     C                   ENDSR
     C     LOGIT         BEGSR
     C                   CALL      'OVLOG'                              50
     C                   PARM                    LAPP
     C                   PARM                    LACT
     C                   PARM                    LTXT
     C                   EVAL      *IN50 = *OFF
     C                   ENDSR
     C     PRT           BEGSR
     C                   CALL      'OVPRT'                              50
     C                   PARM                    PACT
     C                   PARM                    PTXT
     C                   EVAL      *IN50 = *OFF
     C                   ENDSR
     C     LOOKUP        BEGSR
     C                   EVAL      SELUSR = *BLANKS
     C                   CALL      'OVUSRL'                             50
     C                   PARM                    SELUSR
     C                   EVAL      *IN50 = *OFF
     C                   EVAL      *IN03 = *OFF
     C                   EVAL      *IN12 = *OFF
     C                   ENDSR
     C     QUOTE         BEGSR
     C                   CLEAR                   QTXT
     C                   EVAL      QLEN = %LEN(%TRIMR(QSRC))
     C     1             DO        QLEN          I
     C                   EVAL      QTXT = QTXT + %SUBST(QSRC:I:1)
     C                   IF        %SUBST(QSRC:I:1) = ''''
     C                   EVAL      QTXT = QTXT + ''''
     C                   ENDIF
     C                   ENDDO
     C                   ENDSR
     C     TONUM         BEGSR
     C                   EVAL      NVAL = 0
     C                   EVAL      POS = 0
     C     1             DO        6             I
     C                   EVAL      CH = %SUBST(NSTR:I:1)
     C                   IF        CH = ' '
     C                   LEAVE
     C                   ENDIF
     C                   EVAL      POS = %SCAN(CH:'0123456789')
     C                   IF        POS = 0
     C                   EVAL      NERR = '1'
     C                   LEAVE
     C                   ENDIF
     C                   EVAL      NVAL = NVAL * 10 + POS - 1
     C                   ENDDO
     C                   IF        POS = 0
     C                   EVAL      NERR = '1'
     C                   ENDIF
     C                   ENDSR
      * ---- DUE (M/D or M/D/YYYY) into DUEVAL as YYYYMMDD ----
     C     PARSED        BEGSR
     C                   EVAL      NERR = '0'
     C                   EVAL      DUEVAL = 0
     C                   EVAL      DUE = %TRIML(DUE)
     C                   EVAL      DLEN = %LEN(%TRIMR(DUE))
     C                   IF        DLEN > 0
     C                   EVAL      P1 = %SCAN('/':DUE)
     C                   IF        P1 < 2 OR P1 > 3 OR P1 >= DLEN
     C                   EVAL      NERR = '1'
     C                   ELSE
     C                   EVAL      NSTR = %SUBST(DUE:1:P1-1)
     C                   EXSR      TONUM
     C                   EVAL      MM = NVAL
     C                   EVAL      P2 = %SCAN('/':DUE:P1+1)
     C                   IF        P2 = 0
     C                   IF        DLEN - P1 > 2
     C                   EVAL      NERR = '1'
     C                   ELSE
     C                   EVAL      NSTR = %SUBST(DUE:P1+1:DLEN-P1)
     C                   EXSR      TONUM
     C                   EVAL      DD = NVAL
     C                   ENDIF
     C                   TIME                    TS
     C                   MOVE      TS            WSTMP
     C                   EVAL      NSTR = %SUBST(WSTMP:1:4)
     C                   EXSR      TONUM
     C                   EVAL      YY = NVAL
     C                   ELSE
     C                   IF        P2 = P1 + 1 OR P2 - P1 > 3 OR P2 >= DLEN OR
     C                             DLEN - P2 > 4
     C                   EVAL      NERR = '1'
     C                   ELSE
     C                   EVAL      NSTR = %SUBST(DUE:P1+1:P2-P1-1)
     C                   EXSR      TONUM
     C                   EVAL      DD = NVAL
     C                   EVAL      NSTR = %SUBST(DUE:P2+1:DLEN-P2)
     C                   EXSR      TONUM
     C                   EVAL      YY = NVAL
     C                   ENDIF
     C                   ENDIF
     C                   IF        NERR = '0'
     C                   IF        YY < 100
     C                   EVAL      YY = YY + 2000
     C                   ENDIF
     C                   IF        MM < 1 OR MM > 12 OR DD < 1 OR DD > 31
     C                   EVAL      NERR = '1'
     C                   ELSE
     C                   EVAL      DUEVAL = YY * 10000 + MM * 100 + DD
     C                   ENDIF
     C                   ENDIF
     C                   ENDIF
     C                   ENDIF
     C                   ENDSR
