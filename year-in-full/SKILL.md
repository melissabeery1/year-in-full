---
name: year-in-full
description: Read someone's whole year of AI conversations in full, one month at a time, then lay the months side by side and build a private page of the patterns that only show up across the year, each backed by their own dated words. Use when someone wants a deep year-in-review of their own chats, asks what their year with AI says about them, says a recap prompt came back shallow, or has a Claude or ChatGPT data export they want read properly.
---

# Year in Full

A short recap prompt skims. It searches by keyword, pulls a few snippets into one window and writes from there, so it hands people back a list of their own projects. This skill does what a good reviewer does instead: it reads everything the person typed, month by month, in full, and only then compares the months. A pattern counts only when the person's own words, from different months, prove it.

Everything stays on this computer. Never upload the person's messages anywhere, never publish the page, and never quote it outside the page.

## 1. Gather the year

Ask which sources to read, and help them get each one:

- **Claude (claude.ai):** Settings → Privacy → Export data. The email links to a list of files. Each link works once, so download them one at a time. The one that matters is `conversations`.
- **ChatGPT:** Settings → Data controls → Export data. The email has one zip.
- **Claude Code history:** already on this computer in `~/.claude/projects`. Ask before including it.

Ask which year to read. Default to the current year.

## 2. Pull out their words

Make a working folder, for example `~/year-in-full-<year>`, then run:

```bash
python3 scripts/extract.py --out ~/year-in-full-2026 --year 2026 <export.zip> [<another export.zip>] [--claude-code]
```

This writes `raw/<source>-YYYY-MM.md`, holding only the messages the person typed, with time and chat name. Months too big for one read are split into parts. API keys are replaced with `[key removed]`. Tell the person how many of their messages were found per month.

## 3. Read every month in full

Start one subagent per file in `raw/`, in parallel. Pair up very small months (under about 60k characters) into one read. Give each subagent the brief in `references/month-read-brief.md`, with its file paths and output path filled in. Each one writes `notes/<file name>.md`.

Wait for every read. Don't summarise early, and don't do the reads yourself by skimming.

## 4. Lay the months side by side

Read every notes file yourself. Then, before anything else, merge the people: make one list of everyone in the year, with every name each person goes by (full name, nickname, initials, handle, project or folder names), and read each one as a single thread across all the months. People hide under several names, and an unmerged list hides the biggest relationships of the year. Ask the person if two names might be the same person and the notes can't settle it.

Then follow `references/synthesis-guide.md` to find the patterns that only show up across months. This step is the point of the whole exercise, so take your time over it.

## 5. Build the private page

Copy `assets/page-template.html` into the working folder as `year-in-full.html`, along with `assets/room-stone.webp`, `assets/room-sky.mp4` and `assets/room-sky.jpg`. Those three are the room on the first screen: a stone colonnade with clouds drifting past the arches, and a frame on the floor. Fill in every section marked `<!-- FILL -->`. Keep the person's quotes verbatim, typos included.

The title has to celebrate their year (see the synthesis guide). It's written across the floor of the room.

## 6. Choose the picture for the frame

The frame in the room holds one picture, saved as `frame.jpg` in the working folder. Tapping it opens it large with a quote underneath, which you fill in the template's dialog: their own words that go best with the picture, and the date.

- If the export has their own images (ChatGPT exports include the pictures they uploaded and made), pick the one that best fits the deepest pattern and copy it in as `frame.jpg`.
- If an image tool is connected in this session, offer to make one from the deepest pattern: a portrait-shaped photograph or painting with no words in it. Ask before using it, since it may cost them credits.
- Otherwise, ask them for one picture from their year and copy it in.

With no `frame.jpg`, the frame shows an empty mat that says where the picture goes, so the page still works.

Open the page for them locally.

## 7. Hand it over

Say what was read (sources, message counts, months) and what wasn't, in two or three lines. Point them to the page. Remind them that the page and the `raw/` folder contain their private messages. Never offer to publish either one.
