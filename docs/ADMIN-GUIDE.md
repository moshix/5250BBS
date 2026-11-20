# Administrator guide

## Who is an administrator

The first person to open 5250BBS becomes an administrator, and QSECOFR is made one when it enrolls. Administrators can make others administrators under **Users**.

**Administration** is option 10 on the main menu.

| Option | Does |
|---|---|
| 1 | **Users**: enroll, change, disable, enable and remove users |
| 2 | **Groups**: distribution lists for mail and messages |
| 3 | **Activity log**: who did what and when; filter and print it |
| 4 | **Statistics**: how much is stored, and the most active users |
| 5 | **Clean up**: delete old *read* messages, mail and log entries |
| 6 | **Notice**: a break message to every display |
| 7 to 11 | System status, active jobs, disk status, all spooled files, and QSYSOPR messages |
| 12 | **Conferences**: the same list as option 1 on the main menu |

## Users

Everyone is enrolled automatically the first time they open the suite. To add someone in advance, press **F6**. If you also set **Create sign-on** to Y and type a password, the OS/400 user profile is created too, with `OFFICE/BBS` as its first menu. Creating sign-ons needs `*SECADM` special authority. The password is never logged.

**Disabling** a user (option 5) keeps their data but stops them opening the suite. You cannot disable or remove yourself.

## Groups

A group is a name, such as `SALES`, with members. Mail or a message sent to the group name goes to every member. Group names cannot be `ALL`.

## Conferences

Only administrators add, change and delete conferences. Open **Conferences** (option 1 on the main menu, or option 12 here) and:

- **F6** adds a conference: a name and a line saying what it is about.
- `2` changes the name or description.
- `4` deletes a conference with every topic, post and vote in it, after you type `YES`. Karma points already given are kept.

Administrators can also delete any topic, whether or not it has replies, and change any post with **F9** while reading it.

## Authority

The build gives `*PUBLIC *CHANGE` authority to every object in `OFFICE`, so all users can use the suite. Some functions need more:

| Function | Needs |
|---|---|
| Creating sign-ons | `*SECADM` |
| Notice to every display | `*JOBCTL` |
| System status, active jobs and similar options | The authority those commands normally need |

## Where the data lives

All data is in library `OFFICE`:

| File | Holds |
|---|---|
| OVUSERP | Enrolled users |
| OVMSGP, OVMAILP | Messages and mail |
| OVMDELP | Which person has deleted their copy of a memo |
| OVCHATP | Chat lines (never purged) |
| OVONLP | Who is in the group chat |
| OVCONFP, OVTOPP | Conferences and their topics |
| OVPOSTP, OVPSTLP | Posts and their lines |
| OVVOTEP, OVKARMP | Likes, dislikes and karma given for each post, and each user's karma |
| OVNOTEP, OVTASKP, OVPHONP | Notes, tasks and contacts |
| OVGRPP, OVLOGP | Groups and the activity log |
| OVCATP, OVSCORP | Cats and game scores |

Back them up with the library: `SAVLIB LIB(OFFICE)`.

An installation upgraded from an older version still has the data files of the calendar (`OVCALP`, `OVCAUTP`, `OVROOMP`, `OVHOLP`, `OVPREFP`), documents (`OVDOCP`, `OVDOCLP`) and spreadsheets (`OVSHTP`, `OVSHCP`). Nothing uses them any more. The build leaves them alone, so save anything you want and delete them with `DLTF`.
