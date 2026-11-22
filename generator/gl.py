# ---------------- one layout per application ----------------
HI = lambda b: (lambda i: [(' %02d' % (b + i + 1), 'DSPATR(HI)')])
# Messages and mail are plain OS/400 lists: a title on row 2, the folder
# tabs and the count on row 3, column headings on row 4 and NBOX rows below
def lay_msgs(s):
    s.lst2('MLIST', 'M', list(range(5, 5 + NBOX)), 7, 72, ttl=(3, 36, 42), col=(4, 3, 74), colkw=('COLOR(WHT)',), rowkw=HI(60))
    s.ctr(2, 'Work with Messages', 'DSPATR(HI)')
    s.f('MTB1', 18, 'O', 3, 3, 'COLOR(WHT)', ('N41', 'DSPATR(RI)')); s.f('MTB2', 10, 'O', 3, 23, 'COLOR(WHT)', (' 41', 'DSPATR(RI)'))
def lay_mail(s):
    s.lst2('LLIST', 'L', list(range(5, 5 + NBOX)), 7, 72, ttl=(3, 36, 42), col=(4, 3, 74), colkw=('COLOR(WHT)',), rowkw=HI(60))
    s.ctr(2, 'Work with Mail', 'DSPATR(HI)')
    # ' Mailbox (99 new) ' needs 18 characters
    s.f('LTB1', 20, 'O', 3, 3, 'COLOR(WHT)', ('N41', 'DSPATR(RI)')); s.f('LTB2', 8, 'O', 3, 25, 'COLOR(WHT)', (' 41', 'DSPATR(RI)'))
def lay_notes(s):
    # a plain OS/400 "Work with" list: options above the column headings,
    # white headings, the notes in the default green, no frame
    s.lst2('NLIST', 'N', list(range(7, 17)), 9, 66, ocol=4, find=(3, 3, 30), ttl=(3, 50, 28), col=(6, 4, 74), colkw=('COLOR(WHT)',))
    s.ctr(2, 'Work with Notes', 'DSPATR(HI)')
    s.t(4, 3, 'Type options, press Enter.', 'COLOR(BLU)')
    s.t(5, 5, '2=Change   4=Delete', 'COLOR(BLU)')
def lay_users(s):
    rk = lambda i: [(' %02d' % (61 + i), 'COLOR(RED)'), (' %02d' % (71 + i), 'DSPATR(HI)')]
    s.lst2('ULIST', 'U', list(range(6, 16)), 8, 70, find=(3, 3, 30), ttl=(3, 47, 32), col=(5, 3, 74), rowkw=rk)
    s.ctr(2, 'O F F I C E   U S E R S', 'DSPATR(HI)')
    s.t(17, 3, 'Administrators are bright.', 'DSPATR(HI)'); s.t(17, 31, 'Disabled users are red.', 'COLOR(RED)')
def lay_groups(s):
    s.lst2('GLIST', 'G', list(range(6, 16)), 8, 70, ttl=(3, 3, 50), col=(5, 3, 74), lnkw=('COLOR(TRQ)',))
    s.ctr(2, 'D I S T R I B U T I O N   G R O U P S', 'DSPATR(HI)')
    s.t(17, 3, 'Address mail or a message to a group name to reach every member.', 'COLOR(BLU)')
def lay_log(s):
    s.lst2('VLIST', 'V', list(range(6, 16)), 3, 76, find=(3, 3, 30), ttl=(3, 47, 32), col=(5, 3, 76), colkw=('DSPATR(RI)',),
           noopt=True, lnkw=('COLOR(GRN)',))
    s.ctr(2, 'A C T I V I T Y   L O G', 'DSPATR(HI)')
