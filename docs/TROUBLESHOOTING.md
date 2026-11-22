# Troubleshooting

## The build says "Build FAILED for: ..."

The build keeps going past failures and lists every one at the end. If the list is cut off at the edge of the screen, put the cursor on the message and press **F1**.

Each name in the list is one of these:

| Shown as | Means | What to do |
|---|---|---|
| `NAME(IN-USE)` | Someone had that screen open, so it could not be replaced | Leave 5250BBS on every terminal, then build again. `WRKOBJLCK OBJ(OFFICE/NAME) OBJTYPE(*FILE)` shows who has it open |
| `NAME screens` | A screen file (DDS) did not compile | Read its listing, as below |
| `NAME` | A program did not compile | Read its listing. If its screen file also failed, fix that first; the program often fails only because of it |
| `NAME.DDS`, `.RPGLE`, `.CLLE` | That file could not be copied from `/home/office` | Check that it was uploaded, with that exact name |
| `OVxxxxP` | A data file could not be created | Read its listing |

### Reading a compiler listing

1. Run `WRKSPLF`.
2. Find the newest entry whose **File** is the failed name (it is near the bottom), type `5` beside it and press Enter.
3. Type `B` in the **Control** field and press Enter to go to the end.
4. Page up to the **Message Summary**. The messages marked severity 30 or higher are the real errors.
5. To find the lines they refer to, type `*ERROR` or the message ID (such as `RNF7030`) in **Find** and press **F16**.

## "Object not found" when copying a file

The library or source file does not exist yet. Run the setup commands in [INSTALL.md](INSTALL.md) step 1.

## A program stops with message CPF4131 (level check)

A data file has an older layout than the program expects. This only happens if a data file's layout changed between versions. Save the file if it holds anything you want, delete it with `DLTF OFFICE/name`, and build again to create it fresh.

## Characters look wrong, or a screen file fails for no clear reason

The source must be uploaded in **ASCII mode**, and the source files expect code page 37 (US English). If your system uses another language, add `DBFCCSID(37)` to the `CPYFRMSTMF` commands in `BLDBBS`. Never edit the source with a word processor: curly quotes and other non-ASCII characters break the DDS.

## The chat does not refresh by itself

The chat waits for a key, which needs its screen file to be created with `WAITRCD(*NOMAX)`. The build does this. If the chat leaves at once, flickers, or the cursor jumps back to the start of `Say`, build again while nobody is in the chat (the build reports `OVCHAT(IN-USE)` otherwise), so that the screen file is created afresh.

## "Program ... could not be run"

That program did not build. Run the build again and check its listing.
