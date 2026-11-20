CUR = 'You can also put the cursor on a line and press Enter to pick it.'
PG = 'F7 and F8 page backward and forward through a long list.'
F4U = 'F4 opens a list of enrolled users to pick from.'
def H(rec, title, *lines): HELP[rec] = (title, list(lines))
H('MNUREC', 'Main menu', 'Type the number of an option and press Enter.', CUR, '',
  ' 1  Conferences: topics and posts on every subject, likes and karma.',
  ' 2  Group chat: one room shared by everyone who is in it.',
  ' 3  Mail and messages: memos and one-line messages to other users.',
  ' 4  Notes, tasks and phone book: a menu of your own organizer.',
  ' 5  Search posts: find a word in every conference post.',
  ' 6  User directory: who is enrolled.',
  ' 7  Games and the office cat.',
  ' 8  Printed output: everything you printed with a Print key.',
  ' 9  My profile: your name, phone and pop-up messages.',
  '10  Administration: for administrators only.', '',
  'The counts show topics with new posts since your last visit, who is',
  'chatting, new mail and messages, open tasks and your karma.',
  'F3 or 90 signs off.  F5 refreshes the counts.')
H('SUBM', 'Menu', 'Type the number of an option and press Enter, or put the cursor on it', 'and press Enter.', '',
  'The counts show new mail and messages, and open tasks.', 'F12 goes back to the main menu.')
H('PROF', 'My profile', 'Your name, department and phone are shown to other users in the user',
  'directory and in the list that F4 opens when they address a message.', '',
  'Pop-up messages: Y makes new mail and messages appear on',
  'your screen as soon as they arrive.  N lets them wait quietly in your',
  'message queue, with the message light on.  Leave it blank to keep the',
  'present setting.', '',
  'Change any field and press Enter to save.  F12 leaves without saving.')
H('LKSCR', 'User directory', 'Everyone enrolled on the board, with department and karma.', '',
  'Type part of a user ID or name in Find and press Enter to narrow the',
  'list.  F7 and F8 page through it, fifteen users at a time.', '',
  'When you came here with F4 from a To field: type any letter beside a',
  'user, or put the cursor on the user, and press Enter to pick them.',
  'F12 goes back without picking.')
H('MLIST', 'Message Center', 'Short messages sent to you, newest first.  Unread ones are bright and',
  'marked with a star.  The tabs show whether you are looking at your inbox',
  'or the messages you have sent.  F10 switches between them.', '',
  'Options: 4 deletes, 5 shows the message in the box at the bottom, R replies.', CUR, '',
  'F6 sends a new message.  F9 sends one to everybody.', 'F4 searches all of your office items.', PG)
H('MSEND', 'Send a message', 'Type who it is for and one line of text, then press Enter.', '',
  'To can be a user ID, the name of a distribution group, or ALL for everyone.', F4U, '',
  'The person also gets a system message telling them it has arrived.')
H('LLIST', 'Mailbox', 'Memos sent to you, newest first.  Unread ones are bright, with a star.',
  'F10 switches between your mailbox and the mail you have sent.', '', 'Options: 4 deletes, 5 opens the memo.', CUR, '',
  'Deleting takes the memo out of your own folder only.  The other person',
  'keeps their copy until they delete it too.', '',
  'F11 cleans up: it deletes your copies of all mail older than a date.',
  'F6 writes a new memo.  F4 searches all of your items.', PG)
H('LCLEAN', 'Clean up mail', 'Type a date and press Enter.  Every memo sent before that day is deleted',
  'from your folders: B for both, M for your mailbox only, S for your sent',
  'mail only.  Unread memos in your mailbox are deleted too.', '',
  'Only your copies go.  Whoever sent or received a memo keeps it until',
  'they delete it themselves.  F12 leaves without deleting anything.')
H('LCOMP', 'Compose mail', 'Fill in who it is for, a subject and up to eight lines, then press Enter.', '',
  'To can be a user ID, the name of a distribution group, or ALL for everyone.', F4U, '', 'F12 leaves without sending.')
H('LREAD', 'Read mail', 'F6 replies to the sender.', 'F9 forwards the memo to someone else, with the text copied in.',
  'F10 prints the memo.  Find it under Printed output on the main menu.', 'Enter or F12 goes back to the list.')
H('NLIST', 'Notepad', 'Your own notes, oldest first, on a yellow pad.  Nobody else can see them.', '',
  'Type a word in Find and press Enter to show only the notes that contain it.', 'Options: 2 changes a note, 4 deletes it.', CUR, '',
  'F6 writes a new note.  F9 prints all of your notes.', PG)
H('NEDIT', 'Write a note', 'Type the note and press Enter to save it.  F12 leaves without saving.')
H('TLIST', 'To-do list', 'Your to-do list.  [X] marks a finished task.  The letter is the priority:',
  'H high, M medium, L low.  Finished tasks are blue, overdue ones red.',
  'The progress bar shows how much of the list is done.', '',
  'Options: 2 marks a task done, 9 reopens it, 4 deletes it.', 'Cursor on a task and Enter marks it done.', '',
  'F6 adds a task.  F9 prints the list.  F11 removes every finished task.', PG)
H('TADD', 'Add a task', 'Type what needs doing.  The due date and priority are optional.', '',
  'Due date: month/day, such as 3/15, or month/day/year.', 'Priority: H, M or L.  Anything else is taken as M.')
H('PLIST', 'Phone book', 'Your own contacts, in name order.  The card on the right shows one entry.', '',
  'Type part of a name, number or note in Find and press Enter to search.',
  'Put the cursor on a letter of the alphabet line and press Enter to list',
  'only names starting with it.  The * at the end shows every name again.', '',
  'Options: 5 shows the card, 2 changes an entry, 4 deletes it.',
  'Cursor on a name and Enter also shows its card.', '', 'F6 adds an entry.  F9 prints the phone book.', PG)
H('PADD', 'Phone book entry', 'Only the name is required.  Press Enter to save, F12 to leave unchanged.')
H('CMAIN', 'Calendar', 'The top of the screen shows one month.  > marks the day you are looking at',
  'and * marks days that have appointments.  The lower half lists that day.', '',
  'To open another day, put the cursor on it and press Enter, or type a date',
  'such as 3/15 in the Date field and press Enter.',
  'Type 2 beside an appointment to change it, or 4 to delete it.', '',
  'F6 adds an appointment.      F7 and F8 show the previous and next month.',
  'F10 goes back to today.      F11 shows more when a day has over six.',
  'F9 prints the day.           F4 searches all of your office items.', '',
  'The character beside the month moves about once a second.  F5 changes it:',
  'coffee, cat, dog, robot, fish, then none.  Choose none if it gets in the',
  'way of typing.  If the reminder service is running, you get a message 15',
  'minutes before each appointment that has a time.')
H('CADD', 'Add or change an appointment', 'Date: month/day, such as 3/15, or month/day/year.', '',
  'Last day: for something that lasts several days, such as a trip, type the',
  'last day too.  The appointment is added to every day in between, each',
  'marked with its day number, such as (2/5).  Up to 31 days.  Each day can',
  'then be changed or deleted on its own.', '',
  'Time: hours and minutes on the 24-hour clock, such as 9:00 or 14:30.',
  'Leave the time blank for something that lasts all day.  00:00 means',
  'midnight, not all day.', '',
  'Type what it is and press Enter to save.  F12 leaves without saving.')
H('AMENU', 'Administration', 'Type a number and press Enter, or put the cursor on a line and press Enter.', '',
  ' 1  Users: enroll, change, disable and remove office users.', ' 2  Groups: distribution lists for messages and mail.',
  ' 3  Activity log: who did what, and when.', ' 4  Statistics: how much is stored, and who is most active.',
  ' 5  Clean up: delete old read messages, mail and log entries.', ' 6  Notice: a break message to every display.',
  ' 7 to 11  Operating system displays.  These need system authority.', '',
  '12  Conferences: add, change and delete the conferences of the board.')
H('APURGE', 'Clean up old items', 'Deletes read messages and read mail older than the first number of days,',
  'and activity log entries older than the second, for every user.', '', 'Unread items are never deleted.  This cannot be undone.')
H('ANOTE', 'Notice to every display', 'The text is sent as a break message to every display station.', 'You need *JOBCTL special authority for this to work.')
H('ULIST', 'Users', 'Everyone enrolled in the office.', '', 'Type part of a name, ID or department in Find and press Enter to search.',
  'Options: 2 changes a user, 5 disables or enables, 4 removes.', CUR, '',
  'A disabled user cannot open the office.  You cannot disable yourself.', 'F6 enrolls a new user.', PG)
H('UEDIT', 'Enroll or change a user', 'User ID is the OS/400 user profile name.  It cannot be changed later.',
  'Administrator: Y lets the user into the Administration menu.',
  'You cannot take this away from yourself, and the last active',
  'administrator cannot lose it, be disabled or be removed.', '',
  'For a new user, Create sign-on Y also creates the OS/400 user profile with',
  'the password you type, and makes the office menu the first thing they see.',
  'That needs *SECADM special authority.  The password is never logged.')
H('GLIST', 'Groups', 'Each line is one member of one group.', '',
  'Mail or a message addressed to a group name goes to every member.', 'Type 4 beside a line and press Enter to remove that member.', 'F6 adds a member, and creates the group if it is new.', PG)
H('GADD', 'Add a group member', 'Type the group name and the user to add, then press Enter.', F4U, 'You can keep adding members.  F12 goes back to the list.')
H('VLIST', 'Activity log', 'Newest entries first, like a terminal.  Each line shows when, who, where,',
  'the action and a short detail.', '', 'Type part of a user, area or action in Find and press Enter to filter.', 'F9 prints what is listed.', PG)
H('SSTAT', 'Statistics', 'The upper bars show how many items of each kind are stored.',
  'The lower bars show the users with the most activity log entries.', 'Press Enter to go back.')
H('CATSCR', 'The office cat', 'Every user has a cat.  It gets hungrier and less happy as the hours pass.', '',
  'F5 pets it.  F6 feeds it.  F7 plays with it.', 'Type a new name and press Enter to rename it.')
H('GMENU', 'Games', 'Type 1, 2 or 3 and press Enter, or put the cursor on a game and press',
  'Enter.  Your record for each game is shown below the list.')
H('GGUESS', 'Guess the number', 'Type a number from 1 to 100 and press Enter.  You are told whether the',
  'secret number is higher or lower.  Fewer tries is better.  F12 gives up.')
H('GTTT', 'Tic-tac-toe', 'You are X and move first.  Put the cursor on an empty square and press',
  'Enter, or type the number of the square.  The computer answers as O.', '',
  'The computer plays perfectly, so the best you can do is a draw.  It will',
  'win if you make a mistake.', '', 'F5 starts a new game.  F12 goes back.')
H('FLIST', 'Search posts', 'Type a word or part of one after Look for and press Enter.  Capitals', 'do not matter.', '',
  'Every post in every conference is searched; mail, messages and your',
  'own notes are not.  Each post that matches is listed once, with its',
  'conference, its topic, its number in the topic and the first line',
  'that matches.', '',
  'Type 5 beside a result, or put the cursor on it, and press Enter to read',
  'the topic, starting at that post.', PG)

pf('OVCHATP', 'CHATREC', [A('CHROOM', 20), Z('CHSTMP'), A('CHFROM', 10), A('CHTEXT', 60)], ['CHROOM', 'CHSTMP'])
H('CHATSCR', 'Group chat', 'One chat room shared by everyone on the board.  Online, on line 2,',
  'lists who is in the room now.  The screen refreshes by itself every two',
  'seconds, so new lines appear as they are written.', '',
  'Type what you want to say and press Enter to send it.', '',
  'F7 scrolls up to older lines, nineteen at a time, all the way back to',
  'the first line ever written.  F8 scrolls down again.  While you look at',
  'older lines they stay still; only the list of who is here refreshes.',
  'F5 jumps back to the newest lines.', '',
  'F3 leaves the chat.  Everyone sees when you join and leave.', '',
  'If the screen does not refresh by itself on your display, press Enter', 'or F5 to see new lines.')

H('TETRIS', 'Tetris', 'Fit the falling pieces together.  A full row disappears and scores:',
  '100 points for one row, 300 for two, 500 for three and 800 for four.', '',
  'F4 moves left, F5 moves right.  Enter or F6 turns the piece.',
  'F7 moves it down one row, F8 drops it to the bottom.', '',
  'A piece falls one row each second.  The game ends when there is no room',
  'for the next piece.  F9 starts a new game and F3 leaves.', '',
  'Your best score is kept and shown on the games menu.', '',
  'If pieces do not fall by themselves on your display, press Enter to let',
  'time pass.')
HELP['SAYREC'] = HELP['CHATSCR']
