# 5250BBS

**A bulletin board for the green screen.** Conferences with topics and posts, likes, dislikes and karma, a group chat with its whole history, mail, messages and notes, written in ILE RPG IV for IBM AS/400 systems running OS/400 V5R1 or later.

5250BBS is a hobby project, a bulletin board in the spirit of the dial-up BBS, that grew out of an office suite inspired by IBM's OfficeVision. It runs on 5250 terminals and emulators, stores everything in ordinary database files, and builds from source with one command.

```
 BBSMAIN                             5250BBS                         11/20/2026
                        Bulletin Board System for OS/400
  Select one of the following:               Your last visit: 11/19/2026 21:04

        1. Conferences                  3 with new posts
        2. Group chat                   2 chatting now
        3. Mail and messages            1 new
        4. Notes
        5. Search posts
        6. User directory
        7. My profile                   Karma 12
        8. Administration

       90. Sign off






  Selection . . .  ___    Signed on as MOSHIX.  Access: administrator.

 F1=Help   F3=Sign off this menu   F5=Refresh
```

## Starting the board

Every user starts 5250BBS from the OS/400 command line with:

```
GO OFFICE/BBS
```

To make the board the first thing a user sees after signing on, set it as their initial menu:

```
CHGUSRPRF USRPRF(JSMITH) INLMNU(OFFICE/BBS)
```

Sign-ons created from **Administration**, option 1, **Users** start on `OFFICE/BBS` automatically, without a command line. The old `GO OFFICE/OFFICE` still opens the same board.

## Features

| Area | What you get |
|---|---|
| **Conferences** | Administrators add conferences; everyone starts topics and replies. Every topic has at least its opening post. A full-screen post editor of up to 200 lines, reading post by post with Roll Up and Roll Down, changing your own posts, likes and dislikes, and karma points for authors |
| **Mail and messages** | Mail between users with a subject and eight lines, a mailbox and sent mail, reply, forward, `ALL`, unread counts and printing. Deleting a memo removes only your copy; it is gone once both people have deleted it. F11 cleans up mail older than a date. One-line messages too |
| **Group chat** | One room for everyone, where new lines show up when you press Enter, a line showing who is online, and the whole history with F7 and F8 |
| **Notes** | Private notes on a notepad |
| **Search** | Find a word in every conference post, and open the topic at the post that matched |
| **Administration** | Enroll users (optionally creating their sign-on), an activity log, statistics, clean-up of old items, break messages to every display, and the conferences |
| **Everywhere** | Pick with the cursor, F1 help on every screen, F4 user lookup windows, and spooled printing |

## Requirements

- An AS/400 or iSeries running **OS/400 V5R1** or later
- **WebSphere Development Studio** (5722WDS), for the ILE RPG compiler, `CRTBNDRPG`
- TCP/IP with the **FTP server** running, or another way to put files in the IFS
- A user profile with `*ALLOBJ` authority (such as QSECOFR) to build it

## Quick install

Full details are in **[docs/INSTALL.md](docs/INSTALL.md)**.

1. On the AS/400, create the library and folders:
   ```
   MKDIR DIR('/home/office')
   CRTLIB OFFICE
   CRTSRCPF FILE(OFFICE/QCLSRC) RCDLEN(92)
   ```
2. Upload everything in [`src/`](src) to `/home/office` as **ASCII text**. An FTP script is in [`scripts/`](scripts).
3. Build. The build program is `BLDBBS`: copy its source in, compile it, and call it:
   ```
   CPYFRMSTMF FROMSTMF('/home/office/BLDBBS.CLLE') TOMBR('/QSYS.LIB/OFFICE.LIB/QCLSRC.FILE/BLDBBS.MBR') MBROPT(*REPLACE)
   CRTBNDCL PGM(OFFICE/BLDBBS) SRCFILE(OFFICE/QCLSRC) SRCMBR(BLDBBS)
   CALL OFFICE/BLDBBS
   ```
4. Start it:
   ```
   GO OFFICE/BBS
   ```

### Building after an upgrade

The build program is now called **`BLDBBS`**; older versions called it `BLDOFF`. To upgrade:

1. Ask users to leave the board (see below).
2. Upload the new `src/` to `/home/office`, as in step 2, so that `BLDBBS.CLLE` is the new one.
3. Run the three commands in step 3 above. They create and call `BLDBBS`; do **not** call the old `BLDOFF`, which builds the previous version.


- `BLDBBS` creates the new data files for conferences, topics, posts, votes, karma and who is in the chat. It keeps every existing data file, so nothing is lost.
- It also stops the old calendar reminder job, if it is running, and deletes the programs and screen files of the calendar, documents, spreadsheets, games, the office cat, tasks, the phone book and distribution groups (`OVCAL`, `OVREMD`, `OVROOM`, `OVCAUT`, `OVHOLI`, `OVCSRC`, `OVMEET`, `OVDOC`, `OVSHEET`, `OVGAME`, `OVCAT`, `OVTASK`, `OVPHON` and `OVGRPM`). Their data files are kept; see the [Administrator guide](docs/ADMIN-GUIDE.md).
- It deletes the old `BLDOFF` program too. The old source files in `/home/office` (`BLDOFF.CLLE` and those of the removed apps) and their source members in `OFFICE` are no longer used. They do no harm, and you can delete them, for example `RMVM FILE(OFFICE/QCLSRC) MBR(BLDOFF)`.
- The board now opens with `GO OFFICE/BBS`. The library stays `OFFICE`, and the old `GO OFFICE/OFFICE` still works, so sign-ons that start on it keep working. To move them to the new menu: `CHGUSRPRF USRPRF(name) INLMNU(OFFICE/BBS)`.
- Ask users to leave the menu before you build: a screen file that someone has open cannot be replaced, and the build lists it as `IN-USE`.

The build takes a few minutes and ends with either **"5250BBS built"** or a list of anything that failed. See [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) if it fails.

### Starting with a clean slate

To remove every user and everything they stored, run these on the AS/400 after the build, while nobody is using the board (a file that is open cannot be cleared). **Clearing cannot be undone**, so the first two commands save the whole library to the save file `QGPL/BBSBACKUP`. If you need it back: `RSTLIB SAVLIB(OFFICE) DEV(*SAVF) SAVF(QGPL/BBSBACKUP)`.

```
CRTSAVF FILE(QGPL/BBSBACKUP)
SAVLIB LIB(OFFICE) DEV(*SAVF) SAVF(QGPL/BBSBACKUP)
CLRPFM FILE(OFFICE/OVUSERP)
CLRPFM FILE(OFFICE/OVLOCP)
CLRPFM FILE(OFFICE/OVMSGP)
CLRPFM FILE(OFFICE/OVMAILP)
CLRPFM FILE(OFFICE/OVNOTEP)
CLRPFM FILE(OFFICE/OVCHATP)
CLRPFM FILE(OFFICE/OVLOGP)
```

`OVUSERP` holds the users and `OVLOCP` their city and country; the others hold messages, mail, notes, chat lines and the activity log. With the user file empty, **the next person to open 5250BBS becomes its administrator**, so open it yourself straight away. `QSECOFR` also becomes an administrator the first time it opens the board.

Clearing a user does not keep them out: anyone with an OS/400 sign-on who types `GO OFFICE/BBS` is enrolled again as an ordinary user. To stop someone, disable them under **Administration**, option 1, **Users**, or take away their authority to library `OFFICE`.

## Documentation

- [Installing and upgrading](docs/INSTALL.md)
- [User guide](docs/USER-GUIDE.md): every application and its keys
- [Administrator guide](docs/ADMIN-GUIDE.md): users, conferences, data files and authority
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Developing](docs/DEVELOPING.md): how the source is generated, and how to change it
- [Changes](CHANGELOG.md)

## Repository layout

```
src/         The OS/400 source: RPG IV programs, DDS screens and files, CL. Upload these.
generator/   Python that writes everything in src/. Change these, not src/.
             test_generator.py checks the generated source.
docs/        Guides.
scripts/     An FTP upload script.
```

## Status

This is a hobby project, built and tested on a single V5R1 machine. The bulletin board (conferences, posts, karma) and the group chat are the newest code, so build failures there are possible: [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) shows how to read the compiler listing. Back up anything you care about before running it on a system that matters.

## Not affiliated with IBM

5250BBS is an independent project. It is not made, supported or endorsed by IBM. AS/400, iSeries, OS/400, OfficeVision and WebSphere are trademarks of IBM.
