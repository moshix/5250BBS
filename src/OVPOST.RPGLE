     H DFTACTGRP(*YES)
      * OVPOST - 5250BBS
     FOVCONFP   UF A E           K DISK
     FOVTOPP    UF A E           K DISK
     FOVPOSTP   UF A E           K DISK
     FOVPSTLP   UF A E           K DISK
     FOVVOTEP   UF A E           K DISK
     FOVKGIVP   UF A E           K DISK
     FOVKARMP   UF A E           K DISK
     FOVUSERP   IF   E           K DISK
     FOVPOST    CF   E             WORKSTN INFDS(DSPINF)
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
     DEDA                          1292A
     D ED                            76A   DIM(17) OVERLAY(EDA)
     D ED01                          76A   OVERLAY(EDA:1)
     D ED02                          76A   OVERLAY(EDA:77)
     D ED03                          76A   OVERLAY(EDA:153)
     D ED04                          76A   OVERLAY(EDA:229)
     D ED05                          76A   OVERLAY(EDA:305)
     D ED06                          76A   OVERLAY(EDA:381)
     D ED07                          76A   OVERLAY(EDA:457)
     D ED08                          76A   OVERLAY(EDA:533)
     D ED09                          76A   OVERLAY(EDA:609)
     D ED10                          76A   OVERLAY(EDA:685)
     D ED11                          76A   OVERLAY(EDA:761)
     D ED12                          76A   OVERLAY(EDA:837)
     D ED13                          76A   OVERLAY(EDA:913)
     D ED14                          76A   OVERLAY(EDA:989)
     D ED15                          76A   OVERLAY(EDA:1065)
     D ED16                          76A   OVERLAY(EDA:1141)
     D ED17                          76A   OVERLAY(EDA:1217)
     D                 DS
     DRLA                          1368A
     D RL                            76A   DIM(18) OVERLAY(RLA)
     D RL01                          76A   OVERLAY(RLA:1)
     D RL02                          76A   OVERLAY(RLA:77)
     D RL03                          76A   OVERLAY(RLA:153)
     D RL04                          76A   OVERLAY(RLA:229)
     D RL05                          76A   OVERLAY(RLA:305)
     D RL06                          76A   OVERLAY(RLA:381)
     D RL07                          76A   OVERLAY(RLA:457)
     D RL08                          76A   OVERLAY(RLA:533)
     D RL09                          76A   OVERLAY(RLA:609)
     D RL10                          76A   OVERLAY(RLA:685)
     D RL11                          76A   OVERLAY(RLA:761)
     D RL12                          76A   OVERLAY(RLA:837)
     D RL13                          76A   OVERLAY(RLA:913)
     D RL14                          76A   OVERLAY(RLA:989)
     D RL15                          76A   OVERLAY(RLA:1065)
     D RL16                          76A   OVERLAY(RLA:1141)
     D RL17                          76A   OVERLAY(RLA:1217)
     D RL18                          76A   OVERLAY(RLA:1293)
     DPMODE            S              1A
     DPCONF            S              5  0
     DPTOP             S              5  0
     DPPOST            S              5  0
     DSTART            S              5  0
     DKCONF            S              5  0
     DKTOP             S              5  0
     DKPOST            S              5  0
     DTXT              S             76A   DIM(200)
     DNLINES           S              5  0
     DTOPL             S              5  0
     DIDX              S              5  0
     DCLN              S              5  0
     DDIRTY            S              1A
     DWARN             S              1A
     DSAVED            S              1A
     DPOSTED           S              1A
     DETTL             S             70A
     DWSUBJ            S             50A
     DWCONF            S             30A
     DISADM            S              1A
     DTRIES            S              5  0
     DNEWID            S              5  0
     DNPOST            S              5  0
     DCURP             S              5  0
     DLAST             S              7  0
     DAKARM            S              7  0
     DMYV              S              1A
     DMYK              S              1A
     DTOPV             S              7  0
     DNBUF             S              7  0
     DLINE0            S              7  0
     DPLEN             S              5  0
     DLN               S              7  0
     DR                S              5  0
     DWANTP            S              5  0
     DKSEQ             S              5  0
     DHLINE            S             76A
     DTAG              S             11A
     DRMSG             S             74A
     DRP               S              5  0 DIM(18)
     DNEWV             S              1A
     DOLDV             S              1A
     DSETV             S              1A
     DVFND             S              1A
     DWAUTH            S             10A
     DWSTAMP           S               Z
     DEK1              C                   'F6=Insert line at cursor   F9=-
     D                                     Delete line at cursor   F7/F8 -
     D                                     or Roll=Page'
     DEK2              C                   'F1=Help   F10=Post it   F3/F12-
     D                                     =Cancel'
     DRK1              C                   'Enter/F8=Read on  F7=Back  F6=-
     D                                     Reply  F5=Refresh  F12=Topics -
     D                                      F3=Exit  F1=Help'
     DRK2              C                   'Cursor on a post, then:  F9=Ed-
     D                                     it  F10=Like  F11=Dislike  F4=-
     D                                     Give karma'
     C     *ENTRY        PLIST
     C                   PARM                    PMODE
     C                   PARM                    PCONF
     C                   PARM                    PTOP
     C                   PARM                    PPOST
      * keys: a topic, one post of it, and this user's vote on that post
     C     KEY2T         KLIST
     C                   KFLD                    KCONF
     C                   KFLD                    KTOP
     C     KEY3          KLIST
     C                   KFLD                    KCONF
     C                   KFLD                    KTOP
     C                   KFLD                    KPOST
     C     KEYL          KLIST
     C                   KFLD                    KCONF
     C                   KFLD                    KTOP
     C                   KFLD                    KPOST
     C                   KFLD                    KSEQ
     C     KEY4          KLIST
     C                   KFLD                    KCONF
     C                   KFLD                    KTOP
     C                   KFLD                    KPOST
     C                   KFLD                    KUSER
     C                   EVAL      LAPP = 'CONFER'
     C                   EVAL      KCONF = PCONF
     C                   EVAL      KTOP = PTOP
      * the reader opens at post START: the one a search found, else the first
     C                   EVAL      START = 1
     C                   IF        PMODE = 'R' AND PPOST > 1
     C                   EVAL      START = PPOST
     C                   ENDIF
     C                   EVAL      ISADM = 'N'
     C     PGMUSR        CHAIN     USERREC
     C                   IF        %FOUND(OVUSERP)
     C                   EVAL      ISADM = USADM
     C                   ENDIF
     C     KCONF         CHAIN(N)  CONFREC
     C                   IF        %FOUND(OVCONFP)
     C                   EVAL      WCONF = CFNAME
     C                   IF        PMODE = 'N'
     C                   EXSR      NEWTOP
     C                   ELSE
     C                   EXSR      READER
     C                   ENDIF
     C                   ENDIF
     C                   EVAL      *INLR = *ON
      * ---- a new topic: the subject, then the opening post ----
     C     NEWTOP        BEGSR
     C                   EVAL      NSUBJ = *BLANKS
     C                   EVAL      NCNF = 'Conference: ' + WCONF
     C                   EVAL      NMSG = 'Type the subject of the new to' +
     C                             'pic and press Enter.'
     C                   DOW       1 = 1
     C                   EVAL      HDRID = 'BBSNEWTOP'
     C                   EXSR      HDR
     C                   EVAL      NHDR = HDRLN
     C                   EVAL      NFK = 'F1=Help   Enter=Write the open' +
     C                             'ing post   F12=Cancel'
     C                   EXFMT     TPNEW
     C                   EVAL      NMSG = *BLANKS
     C                   IF        *IN03 = *ON OR *IN12 = *ON
     C                   LEAVE
     C                   ENDIF
     C                   IF        NSUBJ = *BLANKS
     C                   EVAL      NMSG = 'A topic needs a subject.'
     C                   ITER
     C                   ENDIF
     C                   EVAL      WSUBJ = %TRIML(NSUBJ)
     C                   EVAL      TXT = *BLANKS
     C                   EVAL      NLINES = 0
     C                   EVAL      ETTL = 'New topic: ' + WSUBJ
     C                   EXSR      EDITOR
     C                   IF        SAVED = '1'
     C                   EXSR      WRTOP
     C                   IF        POSTED = '0'
     C                   EVAL      NMSG = 'The topic could not be saved. ' +
     C                             ' Please try again.'
     C                   ITER
     C                   ENDIF
     C                   ENDIF
     C                   LEAVE
     C                   ENDDO
     C                   EVAL      *IN03 = *OFF
     C                   EVAL      *IN12 = *OFF
     C                   ENDSR
      * ---- write the topic, then its opening post from TXT ----
     C     WRTOP         BEGSR
     C                   EVAL      TRIES = 0
     C                   EVAL      *IN50 = *ON
     C                   DOW       *IN50 = *ON AND TRIES < 5
     C                   EVAL      TRIES = TRIES + 1
     C                   EVAL      *IN50 = *OFF
     C                   EVAL      NEWID = 1
     C     KCONF         SETGT     TOPREC
     C     KCONF         READPE(N) TOPREC
     C                   IF        NOT %EOF(OVTOPP)
     C                   EVAL      NEWID = TPID + 1
     C                   ENDIF
     C                   EVAL      TPCONF = KCONF
     C                   EVAL      TPID = NEWID
     C                   EVAL      TPSUBJ = WSUBJ
     C                   EVAL      TPBY = PGMUSR
     C                   TIME                    TPSTMP
     C                   EVAL      TPLAST = TPSTMP
     C                   EVAL      TPLBY = PGMUSR
     C                   EVAL      TPNPST = 0
     C                   WRITE     TOPREC                               50
     C                   ENDDO
     C                   IF        *IN50 = *OFF
     C                   EVAL      KTOP = NEWID
      * posts, lines or votes left under this number by an older topic go first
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
     C                   EXSR      WRPOST
     C                   IF        POSTED = '1'
     C     KCONF         CHAIN     CONFREC
     C                   IF        %FOUND(OVCONFP)
     C                   EVAL      CFNTOP = CFNTOP + 1
     C                   UPDATE    CONFREC
     C                   ENDIF
     C                   EVAL      LACT = 'NEWTOPIC'
     C                   EVAL      LTXT = WSUBJ
     C                   EXSR      LOGIT
     C                   EXSR      READER
     C                   ELSE
      * no opening post, so no topic either
     C     KEY2T         CHAIN     TOPREC
     C                   IF        %FOUND(OVTOPP)
     C                   DELETE    TOPREC
     C                   ENDIF
     C                   ENDIF
     C                   ENDIF
     C                   EVAL      *IN50 = *OFF
     C                   ENDSR
      * ---- TXT becomes the next post of topic KTOP; POSTED = 1 if done ----
     C     WRPOST        BEGSR
     C                   EVAL      POSTED = '0'
      * the topic may have been deleted while the post was being written
     C     KEY2T         CHAIN(N)  TOPREC
     C                   EVAL      TRIES = 0
     C                   EVAL      *IN50 = *ON
     C                   IF        NOT %FOUND(OVTOPP)
     C                   EVAL      TRIES = 5
     C                   ENDIF
     C                   DOW       *IN50 = *ON AND TRIES < 5
     C                   EVAL      TRIES = TRIES + 1
     C                   EVAL      *IN50 = *OFF
     C                   EVAL      NEWID = 1
     C     KEY2T         SETGT     POSTREC
     C     KEY2T         READPE(N) POSTREC
     C                   IF        NOT %EOF(OVPOSTP)
     C                   EVAL      NEWID = PSID + 1
     C                   ENDIF
     C                   EVAL      PSCONF = KCONF
     C                   EVAL      PSTOP = KTOP
     C                   EVAL      PSID = NEWID
     C                   EVAL      PSBY = PGMUSR
     C                   TIME                    PSSTMP
     C                   EVAL      PSEDTS = PSSTMP
     C                   EVAL      PSNLIN = NLINES
     C                   EVAL      PSLIKE = 0
     C                   EVAL      PSDISL = 0
     C                   WRITE     POSTREC                              50
     C                   ENDDO
     C                   IF        *IN50 = *OFF
     C                   EVAL      KPOST = NEWID
     C                   EVAL      WSTAMP = PSSTMP
     C                   EXSR      WRLINES
     C                   EVAL      POSTED = '1'
     C     KEY2T         CHAIN     TOPREC
     C                   IF        %FOUND(OVTOPP)
     C                   EVAL      TPNPST = TPNPST + 1
     C                   EVAL      TPLAST = WSTAMP
     C                   EVAL      TPLBY = PGMUSR
     C                   UPDATE    TOPREC
     C                   ENDIF
     C     KCONF         CHAIN     CONFREC
     C                   IF        %FOUND(OVCONFP)
     C                   EVAL      CFLAST = WSTAMP
     C                   UPDATE    CONFREC
     C                   ENDIF
     C                   ENDIF
     C                   EVAL      *IN50 = *OFF
     C                   ENDSR
      * ---- replace the stored lines of post KPOST with TXT ----
     C     WRLINES       BEGSR
     C     KEY3          SETLL     PSTLREC
     C     KEY3          READE     PSTLREC
     C                   DOW       NOT %EOF(OVPSTLP)
     C                   DELETE    PSTLREC
     C     KEY3          READE     PSTLREC
     C                   ENDDO
     C     1             DO        NLINES        I
     C                   EVAL      PLCONF = KCONF
     C                   EVAL      PLTOP = KTOP
     C                   EVAL      PLPOST = KPOST
     C                   EVAL      PLSEQ = I
     C                   EVAL      PLTEXT = TXT(I)
     C                   WRITE     PSTLREC
     C                   ENDDO
     C                   ENDSR
      * ---- the editor works on TXT and NLINES; SAVED = 1 when F10 posts ----
     C     EDITOR        BEGSR
     C                   EVAL      TOPL = 1
     C                   EVAL      DIRTY = '0'
     C                   EVAL      WARN = '0'
     C                   EVAL      SAVED = '0'
     C                   EVAL      EMSG = 'Type your post, then press F10' +
     C                             ' to post it.'
     C                   DOW       1 = 1
     C     1             DO        17            I
     C                   EVAL      ED(I) = TXT(TOPL + I - 1)
     C                   ENDDO
     C                   EVAL      HDRID = 'BBSEDIT'
     C                   EXSR      HDR
     C                   EVAL      EHDR = HDRLN
     C                   EVAL      EINF = 'Lines ' + %CHAR(TOPL) + '-' +
     C                             %CHAR(TOPL + 17 - 1) + ' of 200   ' + ETTL
     C                   EVAL      EFK1 = EK1
     C                   EVAL      EFK2 = EK2
     C                   EXFMT     PSEDIT
     C                   EXSR      CSR
     C                   EVAL      EMSG = *BLANKS
     C                   IF        *IN03 = *ON OR *IN12 = *ON
     C                   IF        DIRTY = '1' AND WARN = '0'
     C                   EVAL      WARN = '1'
     C                   EVAL      EMSG = 'Not posted.  F10 posts it.  F3' +
     C                             ' or F12 again throws it away.'
     C                   EVAL      *IN03 = *OFF
     C                   EVAL      *IN12 = *OFF
     C                   ITER
     C                   ENDIF
     C                   LEAVE
     C                   ENDIF
     C                   EVAL      WARN = '0'
      * take what was typed on the screen into the post
     C     1             DO        17            I
     C                   EVAL      IDX = TOPL + I - 1
     C                   IF        ED(I) <> TXT(IDX)
     C                   EVAL      TXT(IDX) = ED(I)
     C                   EVAL      DIRTY = '1'
     C                   ENDIF
     C                   IF        ED(I) <> *BLANKS AND IDX > NLINES
     C                   EVAL      NLINES = IDX
     C                   ENDIF
     C                   ENDDO
      * CLN is the post line under the cursor, 0 when not on a text line
     C                   EVAL      CLN = 0
     C                   IF        CSRROW >= 4 AND CSRROW <= 20
     C                   EVAL      CLN = TOPL + CSRROW - 4
     C                   ENDIF
     C                   SELECT
      * Roll Down and F7 show earlier lines, Roll Up and F8 later ones
     C                   WHEN      *IN07 = *ON OR *IN28 = *ON
     C                   EVAL      TOPL = TOPL - 17
     C                   IF        TOPL < 1
     C                   EVAL      TOPL = 1
     C                   ENDIF
     C                   WHEN      *IN08 = *ON OR *IN27 = *ON
      * the last screen starts at line 184, so every line up to 200 is reachable
     C                   IF        TOPL < 184
     C                   EVAL      TOPL = TOPL + 17
     C                   IF        TOPL > 184
     C                   EVAL      TOPL = 184
     C                   ENDIF
     C                   ELSE
     C                   EVAL      EMSG = 'A post has room for 200 lines.'
     C                   ENDIF
     C                   WHEN      *IN06 = *ON AND CLN > 0
     C                   IF        NLINES >= 200
     C                   EVAL      EMSG = 'The post is full at 200 lines.'
     C                   ELSE
      * move every line from the cursor down by one
     C                   EVAL      J = 200 - 1
     C                   DOW       J >= CLN
     C                   EVAL      TXT(J + 1) = TXT(J)
     C                   EVAL      J = J - 1
     C                   ENDDO
     C                   EVAL      TXT(CLN) = *BLANKS
     C                   IF        CLN <= NLINES
     C                   EVAL      NLINES = NLINES + 1
     C                   ENDIF
     C                   EVAL      DIRTY = '1'
     C                   ENDIF
     C                   WHEN      *IN09 = *ON AND CLN > 0
     C                   EVAL      J = CLN
     C                   DOW       J < 200
     C                   EVAL      TXT(J) = TXT(J + 1)
     C                   EVAL      J = J + 1
     C                   ENDDO
     C                   EVAL      TXT(200) = *BLANKS
     C                   IF        CLN <= NLINES
     C                   EVAL      NLINES = NLINES - 1
     C                   ENDIF
     C                   EVAL      DIRTY = '1'
     C                   WHEN      *IN10 = *ON
     C                   DOW       NLINES > 0 AND TXT(NLINES) = *BLANKS
     C                   EVAL      NLINES = NLINES - 1
     C                   ENDDO
     C                   IF        NLINES = 0
     C                   EVAL      EMSG = 'There is nothing to post yet.'
     C                   ELSE
     C                   EVAL      SAVED = '1'
     C                   LEAVE
     C                   ENDIF
     C                   ENDSL
     C                   ENDDO
     C                   EVAL      *IN03 = *OFF
     C                   EVAL      *IN12 = *OFF
     C                   ENDSR
      * ---- NPOST = posts in the topic (posts are never removed) ----
     C     COUNTP        BEGSR
     C                   EVAL      NPOST = 0
     C                   EVAL      WSUBJ = *BLANKS
     C     KEY2T         CHAIN(N)  TOPREC
     C                   IF        %FOUND(OVTOPP)
     C                   EVAL      WSUBJ = TPSUBJ
     C     KEY2T         SETGT     POSTREC
     C     KEY2T         READPE(N) POSTREC
     C                   IF        NOT %EOF(OVPOSTP)
     C                   EVAL      NPOST = PSID
     C                   ENDIF
     C                   ENDIF
     C                   ENDSR
      * ---- post KPOST into TXT, with its author's karma and my vote ----
     C     LOADP         BEGSR
     C                   EVAL      TXT = *BLANKS
     C                   EVAL      NLINES = 0
     C     KEY3          CHAIN(N)  POSTREC
     C     KEY3          SETLL     PSTLREC
     C     KEY3          READE(N)  PSTLREC
     C                   DOW       NOT %EOF(OVPSTLP) AND NLINES < 200
     C                   EVAL      NLINES = NLINES + 1
     C                   EVAL      TXT(NLINES) = PLTEXT
     C     KEY3          READE(N)  PSTLREC
     C                   ENDDO
     C                   EVAL      AKARM = 0
     C     PSBY          CHAIN(N)  KARMREC
     C                   IF        %FOUND(OVKARMP)
     C                   EVAL      AKARM = KAPTS
     C                   ENDIF
     C                   EVAL      MYV = ' '
     C                   EVAL      MYK = ' '
     C     KEY4          CHAIN(N)  VOTEREC
     C                   IF        %FOUND(OVVOTEP)
     C                   EVAL      MYV = VTVOTE
     C                   EVAL      MYK = VTKARM
     C                   ENDIF
     C                   ENDSR
      * ---- the reader: the whole topic as one text, 18 lines at a time ----
      * TOPV is the line of the topic at the top of the screen.  Each post adds
      * a header line, its PSNLIN lines of text and one empty line, so the
      * length of the topic is known from the post records alone, and only the
      * 18 lines on the screen are read from the post lines.
     C     READER        BEGSR
     C                   EVAL      TOPV = 1
     C                   EVAL      RMSG = *BLANKS
      * START is the post a search found: open the topic there
     C                   EVAL      WANTP = START
     C                   EVAL      START = 1
     C                   IF        WANTP > 1
     C                   EXSR      FINDP
     C                   ENDIF
     C                   DOW       1 = 1
     C                   EXSR      RENDER
     C                   IF        NPOST = 0
     C                   LEAVE
     C                   ENDIF
      * the topic may have got shorter (a post was changed): stay inside it
     C                   IF        TOPV > NBUF
     C                   EVAL      TOPV = NBUF - 18 + 1
     C                   IF        TOPV < 1
     C                   EVAL      TOPV = 1
     C                   ENDIF
     C                   EXSR      RENDER
     C                   ENDIF
     C                   EVAL      HDRID = 'BBSREAD'
     C                   EXSR      HDR
     C                   EVAL      RHDR = HDRLN
     C                   EVAL      RTTL = %TRIMR(WCONF) + ' > ' + WSUBJ
     C                   EVAL      LAST = TOPV + 18 - 1
     C                   IF        LAST > NBUF
     C                   EVAL      LAST = NBUF
     C                   ENDIF
      * line 3: a message, else where we are and whether more follows
     C                   IF        RMSG <> *BLANKS
     C                   EVAL      RINF = RMSG
     C                   ELSE
     C                   IF        LAST < NBUF
     C                   EVAL      RINF = 'Lines ' + %CHAR(TOPV) + '-' +
     C                             %CHAR(LAST) + ' of ' + %CHAR(NBUF) +
     C                             '.   MORE BELOW: Enter or F8 re' + 'ads on.'
     C                   ELSE
     C                   EVAL      RINF = 'End of the topic, ' + %CHAR(NPOST) +
     C                             ' post(s).  F6 writes a reply.'
     C                   ENDIF
     C                   ENDIF
     C                   EVAL      RFK1 = RK1
     C                   EVAL      RFK2 = RK2
     C                   EXFMT     PSREAD
     C                   EXSR      CSR
     C                   EVAL      RMSG = *BLANKS
     C                   IF        *IN03 = *ON OR *IN12 = *ON
     C                   LEAVE
     C                   ENDIF
      * the post the cursor is on, else the first post on the screen
     C                   EVAL      CURP = 0
     C                   IF        CSRROW >= 4 AND CSRROW <= 18 + 3
     C                   EVAL      CURP = RP(CSRROW - 3)
     C                   ENDIF
     C                   IF        CURP = 0
     C                   EVAL      CURP = RP(1)
     C                   ENDIF
     C                   EVAL      KPOST = CURP
     C                   SELECT
     C                   WHEN      *IN07 = *ON OR *IN28 = *ON
     C                   IF        TOPV > 1
     C                   EVAL      TOPV = TOPV - 18
     C                   IF        TOPV < 1
     C                   EVAL      TOPV = 1
     C                   ENDIF
     C                   ELSE
     C                   EVAL      RMSG = 'This is the start of the topic.'
     C                   ENDIF
     C                   WHEN      *IN06 = *ON
     C                   EXSR      REPLY
     C                   WHEN      *IN05 = *ON
     C                   EVAL      RMSG = *BLANKS
     C                   WHEN      *IN09 = *ON AND CURP > 0
     C                   EXSR      LOADP
     C                   EXSR      EDPOST
     C                   WHEN      *IN10 = *ON AND CURP > 0
     C                   EXSR      LOADP
     C                   EVAL      NEWV = 'L'
     C                   EXSR      VOTE
     C                   WHEN      *IN11 = *ON AND CURP > 0
     C                   EXSR      LOADP
     C                   EVAL      NEWV = 'D'
     C                   EXSR      VOTE
     C                   WHEN      *IN04 = *ON AND CURP > 0
     C                   EXSR      LOADP
     C                   EXSR      KARMA
     C                   OTHER
      * Enter, F8 and Roll Up read on
     C                   IF        TOPV + 18 <= NBUF
     C                   EVAL      TOPV = TOPV + 18
     C                   ELSE
     C                   EVAL      RMSG = 'You are at the end of the topi' +
     C                             'c.  F6 writes a reply.'
     C                   ENDIF
     C                   ENDSL
      * say which post a vote or karma point was for
     C                   IF        (*IN10 = *ON OR *IN11 = *ON OR *IN04 = *ON)
     C                             AND RMSG <> *BLANKS
     C                   EVAL      RMSG = 'Post #' + %CHAR(CURP) + ': ' + RMSG
     C                   ENDIF
     C                   ENDDO
     C                   EVAL      *IN03 = *OFF
     C                   EVAL      *IN12 = *OFF
     C                   ENDSR
      * ---- the 18 screen lines from line TOPV; NBUF = lines in the topic ----
      * RP(row) is the post a screen row belongs to.
     C     RENDER        BEGSR
     C                   EXSR      COUNTP
     C                   EVAL      RLA = *BLANKS
     C                   EVAL      RP = 0
     C     1             DO        20            I
     C                   EVAL      *IN(60 + I) = *OFF
     C                   ENDDO
     C                   EVAL      LINE0 = 0
     C     KEY2T         SETLL     POSTREC
     C     KEY2T         READE(N)  POSTREC
     C                   DOW       NOT %EOF(OVPOSTP)
      * this post covers topic lines LINE0+1 to LINE0+PLEN
     C                   EVAL      PLEN = PSNLIN + 2
     C                   IF        LINE0 + PLEN >= TOPV AND LINE0 < TOPV + 18
     C     1             DO        PLEN          J
     C                   EVAL      LN = LINE0 + J
     C                   IF        LN >= TOPV AND LN < TOPV + 18
     C                   EVAL      R = LN - TOPV + 1
     C                   EVAL      RP(R) = PSID
     C                   SELECT
     C                   WHEN      J = 1
     C                   EXSR      POSTHD
     C                   EVAL      RL(R) = HLINE
     C                   EVAL      *IN(60 + R) = *ON
     C                   WHEN      J <= PSNLIN + 1
     C                   EVAL      KPOST = PSID
     C                   EVAL      KSEQ = J - 1
     C     KEYL          CHAIN(N)  PSTLREC
     C                   IF        %FOUND(OVPSTLP)
     C                   EVAL      RL(R) = PLTEXT
     C                   ENDIF
     C                   ENDSL
     C                   ENDIF
     C                   ENDDO
     C                   ENDIF
     C                   EVAL      LINE0 = LINE0 + PLEN
     C     KEY2T         READE(N)  POSTREC
     C                   ENDDO
     C                   EVAL      NBUF = LINE0
     C                   ENDSR
      * ---- the header line of the post in POSTREC ----
     C     POSTHD        BEGSR
     C                   EVAL      AKARM = 0
     C     PSBY          CHAIN(N)  KARMREC
     C                   IF        %FOUND(OVKARMP)
     C                   EVAL      AKARM = KAPTS
     C                   ENDIF
     C                   MOVE      PSSTMP        WSTMP
     C                   EXSR      FMTDT
     C                   EVAL      TAG = *BLANKS
     C                   IF        PSID = NPOST
     C                   EVAL      TAG = 'LAST POST'
     C                   ENDIF
     C                   IF        PSID = 1
     C                   EVAL      TAG = 'FIRST POST'
     C                   ENDIF
     C                   EVAL      HLINE = '#' + %CHAR(PSID)
     C                   IF        TAG <> *BLANKS
     C                   EVAL      HLINE = %TRIMR(HLINE) + ' ' + TAG
     C                   ENDIF
      * the date as MM/DD/YY HH:MM
     C                   EVAL      HLINE = %TRIMR(HLINE) + '  ' + %TRIMR(PSBY) +
     C                             ', karma ' + %CHAR(AKARM) + '  ' +
     C                             %SUBST(WDT:1:6) + %SUBST(WDT:9:8) +
     C                             '  likes ' + %CHAR(PSLIKE) + '  dislikes ' +
     C                             %CHAR(PSDISL)
     C                   ENDSR
      * ---- TOPV = the header line of post WANTP ----
     C     FINDP         BEGSR
     C                   EVAL      LINE0 = 0
     C     KEY2T         SETLL     POSTREC
     C     KEY2T         READE(N)  POSTREC
     C                   DOW       NOT %EOF(OVPOSTP)
     C                   IF        PSID = WANTP
     C                   EVAL      TOPV = LINE0 + 1
     C                   LEAVE
     C                   ENDIF
     C                   EVAL      LINE0 = LINE0 + PSNLIN + 2
     C     KEY2T         READE(N)  POSTREC
     C                   ENDDO
     C                   ENDSR
     C     REPLY         BEGSR
     C                   EVAL      TXT = *BLANKS
     C                   EVAL      NLINES = 0
     C                   EVAL      ETTL = 'Reply to: ' + WSUBJ
     C                   EXSR      EDITOR
     C                   IF        SAVED = '1'
     C                   EXSR      WRPOST
     C                   IF        POSTED = '1'
     C                   EVAL      WANTP = KPOST
     C                   EXSR      FINDP
     C                   EVAL      RMSG = 'Your reply was posted.'
     C                   EVAL      LACT = 'REPLY'
     C                   EVAL      LTXT = WSUBJ
     C                   EXSR      LOGIT
     C                   ELSE
     C                   EVAL      RMSG = 'Not posted: the topic was dele' +
     C                             'ted, or it is busy.  Try again' + '.'
     C                   ENDIF
     C                   ELSE
     C                   EVAL      RMSG = 'Nothing was posted.'
     C                   ENDIF
     C                   ENDSR
      * ---- change a post: its author, or an administrator ----
     C     EDPOST        BEGSR
     C                   IF        PSBY <> PGMUSR AND ISADM <> 'Y'
     C                   EVAL      RMSG = 'You can only change your own p' +
     C                             'osts.'
     C                   ELSE
     C                   EVAL      ETTL = 'Changing post ' + %CHAR(KPOST) +
     C                             ' of: ' + WSUBJ
     C                   EXSR      EDITOR
     C                   IF        SAVED = '1'
     C                   EXSR      WRLINES
     C     KEY3          CHAIN     POSTREC
     C                   IF        %FOUND(OVPOSTP)
     C                   EVAL      PSNLIN = NLINES
     C                   TIME                    PSEDTS
     C                   UPDATE    POSTREC
     C                   ENDIF
     C                   EVAL      RMSG = 'The post was changed.'
     C                   EVAL      LACT = 'CHGPOST'
     C                   EVAL      LTXT = WSUBJ
     C                   EXSR      LOGIT
     C                   ELSE
     C                   EVAL      RMSG = 'The post was not changed.'
     C                   ENDIF
     C                   ENDIF
     C                   ENDSR
      * ---- like (NEWV = L) or dislike (D); the same key takes it back ----
     C     VOTE          BEGSR
     C                   IF        PSBY = PGMUSR
     C                   EVAL      RMSG = 'You cannot vote on your own post.'
     C                   ELSE
     C                   EVAL      OLDV = ' '
     C                   EVAL      VFND = '0'
     C     KEY4          CHAIN     VOTEREC
     C                   IF        %FOUND(OVVOTEP)
     C                   EVAL      VFND = '1'
     C                   EVAL      OLDV = VTVOTE
     C                   ENDIF
     C                   EVAL      SETV = NEWV
     C                   IF        OLDV = NEWV
     C                   EVAL      SETV = ' '
     C                   ENDIF
     C                   IF        VFND = '1'
     C                   EVAL      VTVOTE = SETV
     C                   TIME                    VTSTMP
     C                   UPDATE    VOTEREC
     C                   ELSE
     C                   EVAL      VTCONF = KCONF
     C                   EVAL      VTTOP = KTOP
     C                   EVAL      VTPOST = KPOST
     C                   EVAL      VTUSER = KUSER
     C                   EVAL      VTVOTE = SETV
     C                   EVAL      VTKARM = ' '
     C                   TIME                    VTSTMP
     C                   WRITE     VOTEREC                              50
     C                   ENDIF
      * move the counts on the post from the old vote to the new one; not when
      * the vote could not be written (the same user voting in two sessions)
     C                   IF        *IN50 = *ON
     C                   EVAL      *IN50 = *OFF
     C                   EVAL      SETV = OLDV
     C                   EVAL      RMSG = 'Your vote could not be saved. ' +
     C                             ' Please try again.'
     C                   ELSE
     C     KEY3          CHAIN     POSTREC
     C                   IF        %FOUND(OVPOSTP)
     C                   IF        OLDV = 'L' AND PSLIKE > 0
     C                   EVAL      PSLIKE = PSLIKE - 1
     C                   ENDIF
     C                   IF        OLDV = 'D' AND PSDISL > 0
     C                   EVAL      PSDISL = PSDISL - 1
     C                   ENDIF
     C                   IF        SETV = 'L'
     C                   EVAL      PSLIKE = PSLIKE + 1
     C                   ENDIF
     C                   IF        SETV = 'D'
     C                   EVAL      PSDISL = PSDISL + 1
     C                   ENDIF
     C                   UPDATE    POSTREC
     C                   ENDIF
     C                   SELECT
     C                   WHEN      SETV = 'L'
     C                   EVAL      RMSG = 'You like this post.'
     C                   WHEN      SETV = 'D'
     C                   EVAL      RMSG = 'You dislike this post.'
     C                   OTHER
     C                   EVAL      RMSG = 'Your vote was taken back.'
     C                   ENDSL
     C                   ENDIF
     C                   ENDIF
     C                   ENDSR
      * ---- give the author of the post a karma point: once per post ----
      * OVKGIVP is UNIQUE on giver and post, so the WRITE itself refuses a
      * second point for one post (indicator 50), even from another session.
     C     KARMA         BEGSR
     C                   IF        PSBY = PGMUSR
     C                   EVAL      RMSG = 'You cannot give karma to yourself.'
     C                   ELSE
     C                   EVAL      WAUTH = PSBY
     C                   EVAL      KGFROM = KUSER
     C                   EVAL      KGCONF = KCONF
     C                   EVAL      KGTOP = KTOP
     C                   EVAL      KGPOST = KPOST
     C                   EVAL      KGTO = WAUTH
     C                   TIME                    KGSTMP
     C                   WRITE     KGIVREC                              50
     C                   IF        *IN50 = *ON
     C                   EVAL      *IN50 = *OFF
     C                   EVAL      RMSG = 'You already gave a karma point' +
     C                             ' for this post.'
     C                   ELSE
     C     WAUTH         CHAIN     KARMREC
     C                   IF        %FOUND(OVKARMP)
     C                   EVAL      KAPTS = KAPTS + 1
     C                   TIME                    KALAST
     C                   UPDATE    KARMREC
     C                   ELSE
     C                   EVAL      KAUSER = WAUTH
     C                   EVAL      KAPTS = 1
     C                   TIME                    KALAST
     C                   WRITE     KARMREC                              50
      * someone else wrote the record first: add to theirs
     C                   IF        *IN50 = *ON
     C                   EVAL      *IN50 = *OFF
     C     WAUTH         CHAIN     KARMREC
     C                   IF        %FOUND(OVKARMP)
     C                   EVAL      KAPTS = KAPTS + 1
     C                   UPDATE    KARMREC
     C                   ENDIF
     C                   ENDIF
     C                   ENDIF
     C                   EVAL      RMSG = 'You gave ' + %TRIM(WAUTH) +
     C                             ' a karma point.'
     C                   EVAL      LACT = 'KARMA'
     C                   EVAL      LTXT = 'Gave a point to ' + WAUTH
     C                   EXSR      LOGIT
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
