# Changes

## 1.0 — 5250BBS, the bulletin board

- **Renamed 5250BBS.** It opens with `GO OFFICE/BBS`; the old `GO OFFICE/OFFICE` still works. The library stays `OFFICE`.
- **Conferences.** Administrators add, change and delete conferences. Anyone starts a topic, which is created only together with its opening post, and replies to it. A full-screen post editor of up to 200 lines. Posts are read one at a time, with Roll Up and Roll Down for long ones, and authors (and administrators) can change them.
- **Likes, dislikes and karma.** Every user can like or dislike a post once, and change or take back the vote. Readers can give the author a karma point, once per post.
- **Topics read as one text**: posts follow each other, each with a header line marking FIRST POST and LAST POST, and line 3 says MORE BELOW while there is more. Karma is shown beside the author and on the main menu.
- **Group chat.** One room for everyone, with a line showing who is online, a refresh every two seconds that leaves what you type alone, and the whole history of what people wrote with Roll Up and Roll Down. The one-to-one chat is gone; use messages for that.
- The main menu is now the board's menu, without the small calendar or the animated character. It counts topics with new posts since your last visit, and people in the chat.
- **The calendar has been removed**, with the reminder service, conference rooms, holidays, calendar sharing and meetings. **Documents, spreadsheets, games, the office cat, tasks and the phone book have been removed** too; main menu option 4 now opens the notepad directly. The build deletes their old programs but keeps their data files.
- **Mail** is deleted per person: a memo stays for the other person until they delete it too. **F11** in the mailbox deletes your mail older than a date.
- **Search** looks only in conference posts, and opens the topic at the post it found.
- The **user directory** is a full screen instead of a pop-up window, fifteen users to a page with country and karma.
- **My profile** has city and country instead of department and phone. They are kept in a new data file, `OVLOCP`, which the build creates.
- **Printed output** is gone from the main menu; *My profile* is now option 7 and *Administration* option 8. Printouts still go to the user's output queue.
- **Distribution groups have been removed.** Mail and messages go to a user or `ALL`. The Administration options after *Groups* moved up by one. The build deletes the old program but keeps the data file `OVGRPP`.
- Lists of conferences, topics and search results show fifteen rows, the post editor seventeen lines, and the chat nineteen, so no screen row is idle. The chat scrolls with **F7** and **F8**, and line 2 shows `Online:` users.
- Administration programs check for an administrator themselves, and sign-ons created by 5250BBS have limited capabilities.
- **Plain OS/400 screens** for notes, messages and mail: *Work with Notes*, *Work with Messages* and *Work with Mail*, without frames, drawings or spaced-out titles. Messages and mail list 15 rows; option `5` on a message opens a *Display Message* screen.
- **Group chat** no longer refreshes itself: it shows new lines when you press Enter (or F5, F7, F8), so the cursor stays where you type. `Online:` lists who used the chat in the last 15 minutes.
- The build script is now **`BLDBBS`** (it was `BLDOFF`); it deletes the old `BLDOFF` program.
- The generator refuses anything on a screen past column 79, and `test_generator.py` checks the generated source.

## 0.9 — the OfficeVision calendar

- The calendar now opens on a **Process Calendars** menu, with day, N-day, business-week, boxed month and six-month views, printing, conference rooms, meetings with clash checking, shared calendars, holidays and calendar search.
- The main menu is shorter, with submenus for mail and chat, the organizer, documents, and games.
- The build reports screen files that are in use, instead of failing with no reason given.
- Fixes for the reminder service, the calendar screen file and Tetris.

## 0.8

- Calendar: change appointments, appointments over several days, and all-day separate from midnight.
- The reminder service, and a pop-up messages setting in My profile.
- Tetris, and a tic-tac-toe opponent that cannot be beaten.
- Spreadsheets: type straight into the cells, Tab between them, Enter moves down or right, highlighted row and column, and bar charts.

## 0.7

- Every application has its own main screen: message center, mailbox, notepad, to-do list with a progress bar, phone book with cards, document cards and more.
- Live chat compiles.

## 0.6

- Spreadsheets with formulas.

## 0.5

- Renamed OfficeVibes/400. Live chat. A choice of animated characters on the calendar.

## 0.4

- The look of the original screens, search across everything, and help on every screen.

## 0.3

- The full suite in RPG IV: users, administration, logging, lookups, calendar, documents, printing, games and the office cat.

## 0.2

- The earlier C version, ported to RPG IV.
