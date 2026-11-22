     H DFTACTGRP(*YES)
      * OVTOPC - 5250BBS
     FOVCONFP   UF A E           K DISK
     FOVTOPP    UF A E           K DISK
     FOVPOSTP   UF A E           K DISK
     FOVPSTLP   UF A E           K DISK
     FOVVOTEP   UF A E           K DISK
     FOVKGIVP   UF A E           K DISK
     FOVUSERP   IF   E           K DISK
     FOVTOPC    CF   E             WORKSTN INFDS(DSPINF)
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
     DTLNA                         1080A
     D TLN                           72A   DIM(15) OVERLAY(TLNA)
     D TLN01                         72A   OVERLAY(TLNA:1)
     D TLN02                         72A   OVERLAY(TLNA:73)
     D TLN03                         72A   OVERLAY(TLNA:145)
     D TLN04                         72A   OVERLAY(TLNA:217)
     D TLN05                         72A   OVERLAY(TLNA:289)
     D TLN06                         72A   OVERLAY(TLNA:361)
     D TLN07                         72A   OVERLAY(TLNA:433)
     D TLN08                         72A   OVERLAY(TLNA:505)
     D TLN09                         72A   OVERLAY(TLNA:577)
     D TLN10                         72A   OVERLAY(TLNA:649)
     D TLN11                         72A   OVERLAY(TLNA:721)
     D TLN12                         72A   OVERLAY(TLNA:793)
     D TLN13                         72A   OVERLAY(TLNA:865)
     D TLN14                         72A   OVERLAY(TLNA:937)
     D TLN15                         72A   OVERLAY(TLNA:1009)
     D                 DS
     DTOPA                           30A
     D TOP                            2A   DIM(15) OVERLAY(TOPA)
     D TOP01                          2A   OVERLAY(TOPA:1)
     D TOP02                          2A   OVERLAY(TOPA:3)
     D TOP03                          2A   OVERLAY(TOPA:5)
     D TOP04                          2A   OVERLAY(TOPA:7)
     D TOP05                          2A   OVERLAY(TOPA:9)
     D TOP06                          2A   OVERLAY(TOPA:11)
     D TOP07                          2A   OVERLAY(TOPA:13)
     D TOP08                          2A   OVERLAY(TOPA:15)
     D TOP09                          2A   OVERLAY(TOPA:17)
     D TOP10                          2A   OVERLAY(TOPA:19)
     D TOP11                          2A   OVERLAY(TOPA:21)
     D TOP12                          2A   OVERLAY(TOPA:23)
     D TOP13                          2A   OVERLAY(TOPA:25)
     D TOP14                          2A   OVERLAY(TOPA:27)
     D TOP15                          2A   OVERLAY(TOPA:29)
     DPCONF            S              5  0
     DKCONF            S              5  0
     DKTOP             S              5  0
     DWTOP             S              5  0
     DWMODE            S              1A
     DKT               S              5  0 DIM(15)
     DW5               S              5A
     DWCONF            S             30A
     DISADM            S              1A
     DWPOST            S              5  0 INZ(0)
     DCOLH             C                   'Opt Subject                   -
     D                                                Started by Posts La-
     D                                     st post'
     DFK1              C                   '5=Read  4=Delete   or put the -
     D                                     cursor on a topic and press En-
     D                                     ter'
     DFK2              C                   'F1=Help  F3=Exit  F5=Refresh  -
     D                                     F6=New topic  F7/F8=Page  F12=-
     D                                     Back'
     C     *ENTRY        PLIST
     C                   PARM                    PCONF
     C     KEY2T         KLIST
     C                   KFLD                    KCONF
     C                   KFLD                    KTOP
     C                   EVAL      LAPP = 'CONFER'
     C                   EVAL      KCONF = PCONF
     C                   EVAL      ISADM = 'N'
     C     PGMUSR        CHAIN     USERREC
     C                   IF        %FOUND(OVUSERP)
     C                   EVAL      ISADM = USADM
     C                   ENDIF
     C     KCONF         CHAIN(N)  CONFREC
     C                   IF        NOT %FOUND(OVCONFP)
     C                   EVAL      *INLR = *ON
     C                   RETURN
     C                   ENDIF
     C                   EVAL      WCONF = CFNAME
     C                   EVAL      TDSC = CFDESC
      * centre the conference name on line 2
     C                   EVAL      NLEN = %LEN(%TRIM(WCONF))
     C                   EVAL      TCNF = *BLANKS
     C                   EVAL      %SUBST(TCNF:%DIV(74 - NLEN:2) + 1:NLEN) =
     C                             %TRIM(WCONF)
     C                   DOW       *IN03 = *OFF AND *IN12 = *OFF
     C                   EXSR      LOAD
     C                   IF        PGNO > 0 AND BASE >= NMATCH
     C                   EVAL      PGNO = 0
     C                   EXSR      LOAD
     C                   ENDIF
     C                   EVAL      HDRID = 'BBSTOPIC'
     C                   EXSR      HDR
     C                   EVAL      THDR = HDRLN
     C                   EVAL      TTTL = TTLW
     C                   EVAL      TCOL = COLH
     C                   EVAL      TMSG = MSG
     C                   EVAL      TFK1 = FK1
     C                   EVAL      TFK2 = FK2
     C                   EVAL      MSG = *BLANKS
     C                   EXFMT     TPLIST
     C                   EXSR      CSR
     C                   EVAL      CSRSEL = CSRROW - 5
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
     C                   EVAL      WMODE = 'N'
     C                   EVAL      WTOP = 0
     C                   EXSR      CALLP
     C                   EVAL      PGNO = 0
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
     C                   IF        TOP(ROW) <> *BLANKS
     C                   EVAL      ANYOP = 1
     C                   ENDIF
     C                   ENDDO
     C                   IF        ANYOP = 0 AND CSRSEL > 0
     C                   EVAL      TOP(CSRSEL) = '5'
     C                   ENDIF
     C                   EVAL      DCNT = 0
     C     1             DO        NSHOW         ROW
     C                   EVAL      OP = %TRIM(TOP(ROW))
     C                   IF        OP <> *BLANKS
     C                   EVAL      KTOP = KT(ROW)
     C                   SELECT
     C                   WHEN      OP = '5'
     C                   EVAL      WMODE = 'R'
     C                   EVAL      WTOP = KTOP
     C                   EXSR      CALLP
     C                   WHEN      OP = '4'
     C                   EXSR      DELTOP
     C                   OTHER
     C                   EVAL      MSG = 'Use 5 to read a topic or 4 to ' +
     C                             'delete one.'
     C                   ENDSL
     C                   ENDIF
     C                   ENDDO
     C                   IF        DCNT > 0
     C                   EVAL      MSG = %CHAR(DCNT) + ' topic(s) deleted.'
     C                   EVAL      LACT = 'DELETE'
     C                   EVAL      LTXT = %CHAR(DCNT) + ' topic(s)'
     C                   EXSR      LOGIT
     C                   ENDIF
     C                   ENDDO
     C                   EVAL      *INLR = *ON
     C     CALLP         BEGSR
     C                   CALL      'OVPOST'                             50
     C                   PARM                    WMODE
     C                   PARM                    KCONF
     C                   PARM                    WTOP
     C                   PARM                    WPOST
     C                   IF        *IN50 = *ON
     C                   EVAL      MSG = 'Program OVPOST could not be run.'
     C                   EVAL      *IN50 = *OFF
     C                   ENDIF
     C                   ENDSR
      * ---- one page of topics, the newest (highest number) first ----
     C     LOAD          BEGSR
     C                   EVAL      TLNA = *BLANKS
     C                   EVAL      NMATCH = 0
     C                   EVAL      BASE = PGNO * 15
     C     KCONF         SETGT     TOPREC
     C     KCONF         READPE(N) TOPREC
     C                   DOW       NOT %EOF(OVTOPP)
     C                   EVAL      NMATCH = NMATCH + 1
     C                   IF        NMATCH > BASE AND NMATCH <= BASE + 15
     C                   EVAL      ROW = NMATCH - BASE
     C                   MOVE      TPLAST        WSTMP
     C                   EXSR      FMTDT
     C                   EVAL      W5 = %CHAR(TPNPST)
     C                   EVAL      TLN(ROW) = %SUBST(TPSUBJ:1:36) + ' ' + TPBY +
     C                             ' ' + W5 + ' ' + WDT
     C                   EVAL      KT(ROW) = TPID
     C                   ENDIF
     C     KCONF         READPE(N) TOPREC
     C                   ENDDO
     C                   EVAL      NSHOW = NMATCH - BASE
     C                   IF        NSHOW > 15
     C                   EVAL      NSHOW = 15
     C                   ENDIF
     C                   IF        NSHOW < 0
     C                   EVAL      NSHOW = 0
     C                   ENDIF
     C                   EVAL      TTLW = %CHAR(NMATCH) +
     C                             ' topic(s), the newest first'
     C                   IF        NMATCH = 0
     C                   EVAL      TTLW = 'No topics yet.  Press F6 to st' +
     C                             'art the first one.'
     C                   ENDIF
     C                   ENDSR
      * ---- delete a topic: its author may until it has replies ----
     C     DELTOP        BEGSR
     C     KEY2T         CHAIN     TOPREC
     C                   IF        %FOUND(OVTOPP)
     C                   IF        ISADM <> 'Y' AND TPBY <> PGMUSR
     C                   UNLOCK    OVTOPP
     C                   EVAL      MSG = 'You can only delete topics you' +
     C                             ' started.'
     C                   ELSE
     C                   IF        ISADM <> 'Y' AND TPNPST > 1
     C                   UNLOCK    OVTOPP
     C                   EVAL      MSG = 'This topic has replies.  Only ' +
     C                             'an administrator can delete it' + ' now.'
     C                   ELSE
     C                   DELETE    TOPREC
     C                   EVAL      DCNT = DCNT + 1
     C     KEY2T         SETLL     POSTREC
     C     KEY2T         READE     POSTREC
     C                   DOW       NOT %EOF(OVPOSTP)
     C                   DELETE    POSTREC
     C     KEY2T         READE     POSTREC
     C                   ENDDO
     C     KEY2T         SETLL     PSTLREC
     C     KEY2T         READE     PSTLREC
     C                   DOW       NOT %EOF(OVPSTLP)
     C                   DELETE    PSTLREC
     C     KEY2T         READE     PSTLREC
     C                   ENDDO
     C     KEY2T         SETLL     VOTEREC
     C     KEY2T         READE     VOTEREC
     C                   DOW       NOT %EOF(OVVOTEP)
     C                   DELETE    VOTEREC
     C     KEY2T         READE     VOTEREC
     C                   ENDDO
     C     *LOVAL        SETLL     KGIVREC
     C                   READ      KGIVREC
     C                   DOW       NOT %EOF(OVKGIVP)
     C                   IF        KGCONF = KCONF AND KGTOP = KTOP
     C                   DELETE    KGIVREC
     C                   ELSE
     C                   UNLOCK    OVKGIVP
     C                   ENDIF
     C                   READ      KGIVREC
     C                   ENDDO
     C     KCONF         CHAIN     CONFREC
     C                   IF        %FOUND(OVCONFP)
     C                   IF        CFNTOP > 0
     C                   EVAL      CFNTOP = CFNTOP - 1
     C                   ENDIF
     C                   UPDATE    CONFREC
     C                   ENDIF
     C                   ENDIF
     C                   ENDIF
     C                   ENDIF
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
