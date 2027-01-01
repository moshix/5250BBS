# User guide

Start 5250BBS with `GO OFFICE/BBS`, or sign on if it has been made your first screen.

## Things that work everywhere

- **Pick with the cursor.** On any menu or list, put the cursor on a line and press Enter instead of typing a number or an option.
- **F1 or Help** shows a help page for the screen you are on.
- **F3** leaves; **F12** goes back one screen.
- **F4 on a "To" or user field** opens a window of enrolled users. Type part of a name in Find to narrow it.
- **F7 and F8** page backward and forward through long lists.
- **Print keys** write a spooled report. It goes to your OS/400 output queue; see [Printouts](#printouts).

## The main menu

| Option | Opens |
|---|---|
| 1 | Conferences |
| 2 | Group chat |
| 3 | Mail and messages (a menu) |
| 4 | Notes |
| 5 | Search posts |
| 6 | User directory: everyone enrolled, with country and karma |
| 7 | My profile |
| 8 | Administration (administrators only) |
| 90 | Sign off the menu |

The counts beside the options show the topics with new posts since your last visit, how many people are in the group chat, new mail and messages, and your karma. The top right corner shows when you last visited.

## Conferences

A conference is a place for one subject. It holds **topics**, and each topic holds **posts**, the first one written by whoever started the topic.

- **The conference list**: `5` or the cursor opens a conference. Administrators also add one with **F6**, change one with `2` and delete one with `4`. Deleting a conference deletes everything in it, so you are asked to type `YES` first.
- **The topic list**: newest topics first, with how many posts each has and when the latest was written. `5` or the cursor reads a topic. **F6** starts a new one: type the subject, then write the opening post. The topic only exists once its opening post is posted. `4` deletes a topic you started, as long as nobody has replied yet. Administrators can delete any topic.
- **Reading**: the topic reads as one text, the opening post first. Each post starts with a bright line giving its number, **FIRST POST** or **LAST POST**, the author and their karma, the date, and its likes and dislikes. Line 3 says **MORE BELOW** while there is more to read. **Enter**, **F8** or **Roll Up** reads on; **F7** or **Roll Down** goes back.
- **Replying and changing**: **F6** writes a reply, which is added at the end of the topic. To change a post you wrote, put the cursor on it and press **F9**. Administrators can change any post.
- **Likes and karma**: put the cursor on a post, then **F10** likes it and **F11** dislikes it. Press the same key again to take your vote back, or the other key to change it. **F4** gives the post's author a karma point, once for each post. You cannot vote on or give karma to your own posts. Karma adds up across every conference. Without the cursor on a post, these keys act on the first post on the screen.

### The post editor

You type on seventeen lines at a time, and a post can have up to 200 lines. **Roll Up and Roll Down**, or **F8 and F7**, page through it. **F6** inserts a line at the cursor and **F9** deletes the line at the cursor. **F10** posts it; an empty post cannot be posted. **F3** or **F12** warns you once if you have typed something, and throws it away if you press it again.

## Group chat

One room for everyone on the board. Line 2, `Online:`, lists who is in the room. Type a line and press Enter to send it. The lines other people wrote show up when you press Enter (or F5); press Enter with an empty `Say` field to look for new lines without sending anything.

**F7** scrolls up through the history, 19 lines at a time, all the way to the first line ever written. **F8** scrolls down again. The screen never changes by itself, so the cursor stays where you are typing; `Online:` lists everyone who has used the chat in the last 15 minutes and has not left it with F3. **F5** jumps back to the newest lines.

## Messages

Short, one-line messages. **F6** sends one, **F9** sends to everyone, and **F10** switches between your inbox and what you sent. Option `5` shows the whole message on a screen of its own (which marks it read), `R` replies and `4` deletes. You can address a user or `ALL`.

## Mail

Memos to other users, with a subject and up to eight lines. **F6** writes one, and option `5` opens one. While reading, **F6** replies, **F9** forwards and **F10** prints. You can send to a user or `ALL`.

**F10** switches between your **mailbox** (mail sent to you) and your **sent mail**.

**Deleting** with `4` takes a memo out of your own folder only. The other person keeps their copy until they delete it too, and only then is the memo gone for good.

**Cleaning up**: **F11** deletes your copies of all mail sent before a date you type, such as `1/31/2026`. Choose `B` for both folders, `M` for your mailbox only or `S` for your sent mail only. Unread mail in your mailbox is deleted too. As with `4`, the other person keeps theirs.

## Notes

Option 4 opens *Work with Notes* straight away: your own private notes. F6 adds a note; `2` changes and `4` deletes. Find narrows the list.

## Search posts

Type a word, or part of one, and press Enter. Every post in every conference is searched, but not mail, messages or your own notes. Capitals don't matter. Each matching post is listed once, showing its conference, topic, number and the first line that matches, fifteen to a page. `5` or the cursor opens the topic at that post.

## Printouts

Printouts are made by the Print keys: **F9** on the notes list, and **F10** while reading a memo; administrators also print the activity log with **F9**. Each printout waits in your output queue as a spooled file. To see them, use the OS/400 command `WRKSPLF` outside the board; if your sign-on has no command line, ask an administrator, who can see all printouts under **Administration**, option 9. Put `5` beside one to look at it, `4` to delete it, or `6` to release it to a printer. Your system decides which printer it goes to.

## My profile

Your name, city and country. Others see your name and country in the user directory; administrators also see your city. **Pop-up messages**: Y makes mail and message notices appear the moment they arrive; N lets them wait in your message queue.
