     H DFTACTGRP(*YES)
      * OVFIND - 5250BBS
     FOVPSTLP   IF   E           K DISK
     FOVCONFP   IF   E           K DISK
     FOVTOPP    IF   E           K DISK
     FOVFIND    CF   E             WORKSTN INFDS(DSPINF)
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
     DKS               S               Z   DIM(10)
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
     DFLNA                         1080A
     D FLN                           72A   DIM(15) OVERLAY(FLNA)
     D FLN01                         72A   OVERLAY(FLNA:1)
     D FLN02                         72A   OVERLAY(FLNA:73)
     D FLN03                         72A   OVERLAY(FLNA:145)
     D FLN04                         72A   OVERLAY(FLNA:217)
     D FLN05                         72A   OVERLAY(FLNA:289)
     D FLN06                         72A   OVERLAY(FLNA:361)
     D FLN07                         72A   OVERLAY(FLNA:433)
     D FLN08                         72A   OVERLAY(FLNA:505)
     D FLN09                         72A   OVERLAY(FLNA:577)
     D FLN10                         72A   OVERLAY(FLNA:649)
     D FLN11                         72A   OVERLAY(FLNA:721)
     D FLN12                         72A   OVERLAY(FLNA:793)
     D FLN13                         72A   OVERLAY(FLNA:865)
     D FLN14                         72A   OVERLAY(FLNA:937)
     D FLN15                         72A   OVERLAY(FLNA:1009)
     D                 DS
     DFOPA                           30A
     D FOP                            2A   DIM(15) OVERLAY(FOPA)
     D FOP01                          2A   OVERLAY(FOPA:1)
     D FOP02                          2A   OVERLAY(FOPA:3)
     D FOP03                          2A   OVERLAY(FOPA:5)
     D FOP04                          2A   OVERLAY(FOPA:7)
     D FOP05                          2A   OVERLAY(FOPA:9)
     D FOP06                          2A   OVERLAY(FOPA:11)
     D FOP07                          2A   OVERLAY(FOPA:13)
     D FOP08                          2A   OVERLAY(FOPA:15)
     D FOP09                          2A   OVERLAY(FOPA:17)
     D FOP10                          2A   OVERLAY(FOPA:19)
     D FOP11                          2A   OVERLAY(FOPA:21)
     D FOP12                          2A   OVERLAY(FOPA:23)
     D FOP13                          2A   OVERLAY(FOPA:25)
     D FOP14                          2A   OVERLAY(FOPA:27)
     D FOP15                          2A   OVERLAY(FOPA:29)
     DULINE            S             76A
     DKC               S              5  0 DIM(15)
     DKT               S              5  0 DIM(15)
     DKP               S              5  0 DIM(15)
     DLCONF            S              5  0
     DLTOP             S              5  0
     DLPOST            S              5  0
     DWMODE            S              1A
     DWCONF            S              5  0
     DWTOP             S              5  0
     DWPOST            S              5  0
     DWCNF             S             30A
     DWSUBJ            S             50A
     DCOLH             C                   'Opt  Conference > topic  #post-
     D                                     : the line that matches'
     DFK1              C                   '5=Read the topic at that post -
     D                                       or put the cursor on a resul-
     D                                     t and press Enter'
     DFK2              C                   'F1=Help  F3=Exit  F7/F8=Page'
     C     KEYT          KLIST
     C                   KFLD                    PLCONF
     C                   KFLD                    PLTOP
     C                   EVAL      LAPP = 'SEARCH'
     C                   DOW       *IN03 = *OFF AND *IN12 = *OFF
     C                   EXSR      LOAD
     C                   IF        PGNO > 0 AND BASE >= NMATCH
     C                   EVAL      PGNO = 0
     C                   EXSR      LOAD
     C                   ENDIF
     C                   EVAL      HDRID = 'BBSFIND'
     C                   EXSR      HDR
     C                   EVAL      FHDR = HDRLN
     C                   EVAL      FTTL = TTLW
     C                   EVAL      FCOL = COLH
     C                   EVAL      FMSG = MSG
     C                   EVAL      FFK1 = FK1
     C                   EVAL      FFK2 = FK2
     C                   EVAL      MSG = *BLANKS
     C                   EXFMT     FLIST
     C                   EXSR      CSR
     C                   EVAL      CSRSEL = CSRROW - 5
     C                   IF        CSRSEL < 1 OR CSRSEL > NSHOW OR CSRCOL < 7
     C                   EVAL      CSRSEL = 0
     C                   ENDIF
     C                   EVAL      UNEED = %TRIML(FFND)
     C     LCASE:UCASE   XLATE     UNEED         UNEED
     C                   IF        *IN03 = *ON OR *IN12 = *ON
     C                   LEAVE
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
     C                   IF        FOP(ROW) <> *BLANKS
     C                   EVAL      ANYOP = 1
     C                   ENDIF
     C                   ENDDO
     C                   IF        ANYOP = 0 AND CSRSEL > 0
     C                   EVAL      FOP(CSRSEL) = '5'
     C                   ENDIF
      * open the first result that has a 5 beside it
     C     1             DO        NSHOW         ROW
     C                   IF        %TRIM(FOP(ROW)) = '5'
     C                   EVAL      WMODE = 'R'
     C                   EVAL      WCONF = KC(ROW)
     C                   EVAL      WTOP = KT(ROW)
     C                   EVAL      WPOST = KP(ROW)
     C                   CALL      'OVPOST'                             50
     C                   PARM                    WMODE
     C                   PARM                    WCONF
     C                   PARM                    WTOP
     C                   PARM                    WPOST
     C                   IF        *IN50 = *ON
     C                   EVAL      MSG = 'Program OVPOST could not be run.'
     C                   EVAL      *IN50 = *OFF
     C                   ENDIF
     C                   LEAVE
     C                   ENDIF
     C                   ENDDO
     C                   ENDDO
     C                   EVAL      *INLR = *ON
      * ---- one page of matching posts ----
      * The post lines come in key order (conference, topic, post, line), so the
      * lines of one post are together: once a post has matched, its other
      * lines are skipped.
     C     LOAD          BEGSR
     C                   EVAL      FLNA = *BLANKS
     C                   EVAL      NMATCH = 0
     C                   EVAL      BASE = PGNO * 15
     C                   EVAL      TTLW = 'Type a word or part of one, an' +
     C                             'd press Enter.'
     C                   IF        UNEED <> *BLANKS
     C                   EVAL      LCONF = 0
     C                   EVAL      LTOP = 0
     C                   EVAL      LPOST = 0
     C     *LOVAL        SETLL     PSTLREC
     C                   READ      PSTLREC
     C                   DOW       NOT %EOF(OVPSTLP)
     C                   IF        PLCONF <> LCONF OR PLTOP <> LTOP OR PLPOST <>
     C                             LPOST
     C                   EVAL      ULINE = PLTEXT
     C     LCASE:UCASE   XLATE     ULINE         ULINE
     C                   IF        %SCAN(%TRIMR(UNEED):ULINE) > 0
     C                   EVAL      LCONF = PLCONF
     C                   EVAL      LTOP = PLTOP
     C                   EVAL      LPOST = PLPOST
     C                   EVAL      NMATCH = NMATCH + 1
     C                   IF        NMATCH > BASE AND NMATCH <= BASE + 15
     C                   EVAL      ROW = NMATCH - BASE
     C                   EXSR      NAMES
     C                   EVAL      FLN(ROW) = %TRIMR(%SUBST(WCNF:1:16)) + ' > '
     C                             + %TRIMR(%SUBST(WSUBJ:1:24)) + ' #' +
     C                             %CHAR(PLPOST) + ': ' + %TRIM(PLTEXT)
     C                   EVAL      KC(ROW) = PLCONF
     C                   EVAL      KT(ROW) = PLTOP
     C                   EVAL      KP(ROW) = PLPOST
     C                   ENDIF
     C                   ENDIF
     C                   ENDIF
     C                   READ      PSTLREC
     C                   ENDDO
     C                   EVAL      TTLW = %CHAR(NMATCH) + ' post(s) found'
     C                   ENDIF
     C                   EVAL      NSHOW = NMATCH - BASE
     C                   IF        NSHOW > 15
     C                   EVAL      NSHOW = 15
     C                   ENDIF
     C                   IF        NSHOW < 0
     C                   EVAL      NSHOW = 0
     C                   ENDIF
     C                   ENDSR
      * ---- the names of the conference and topic of the current post line ----
     C     NAMES         BEGSR
     C                   EVAL      WCNF = '?'
     C                   EVAL      WSUBJ = '?'
     C     PLCONF        CHAIN     CONFREC
     C                   IF        %FOUND(OVCONFP)
     C                   EVAL      WCNF = CFNAME
     C                   ENDIF
     C     KEYT          CHAIN     TOPREC
     C                   IF        %FOUND(OVTOPP)
     C                   EVAL      WSUBJ = TPSUBJ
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
