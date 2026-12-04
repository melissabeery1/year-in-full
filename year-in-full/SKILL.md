---
name: year-in-full
description: Read someone's whole year of AI conversations in full, one month at a time, then lay the months side by side and build a private page of the patterns that only show up across the year, each backed by their own dated words. Use when someone wants a deep year-in-review of their own chats, asks what their year with AI says about them, says a recap prompt came back shallow, or has a Claude or ChatGPT data export they want read properly.
---

# Year in Full

A short recap prompt skims. It searches by keyword, pulls a few snippets into one window and writes from there, so it hands people back a list of their own projects. This skill does what a good reviewer does instead: it reads everything the person typed, month by month, in full, and only then compares the months. A pattern counts only when the person's own words, from different months, prove it.

Everything stays on this computer. Never upload the person's messages anywhere, never publish the page, and never quote it outside the page.

## 1. Gather the pictures they already have

Every section of the page sits beside a framed picture, and the best ones come from the person's own year. Collect them first, into `pictures-found` inside the working folder (`~/year-in-full-<year>`; make it now), and catalogue every one with its date and, for AI pictures, the prompt they typed. Pictures get chosen later by date and meaning, so the catalog matters more than the pile.

- **Their image accounts.** If an image tool is connected in this session (Runway, Higgsfield, Krea, OpenArt or similar), page back through what they already made this year, month by month, not just the newest page of results. Take up to 8 stills per month, spread across the month, favouring ones they made more than once or kept working on. For each one, download it and record it: `python3 scripts/pictures.py add <working folder>/pictures-found <file> --date YYYY-MM-DD --prompt "the prompt they typed" --source Runway`. Listing and downloading pictures they already have costs nothing. Never start a new generation in this step.
- **Their photos.** Ask for 6 to 12 photos from their year, from their phone or anywhere: the desk, the trip, the dog, the launch night. Copy them in. Photos carry their own dates, and the page is better with their life in it. This is the main source for anyone who doesn't make AI images.
- **AI pictures on their computer.** Ask if they keep AI pictures anywhere (Downloads, a Midjourney folder) and copy in the ones they point to.
- **Their export.** ChatGPT exports carry the images they made and uploaded. `extract.py` copies those in during step 3, with each one's date, chat and the prompt typed just before it.

Then run `python3 scripts/pictures.py build <working folder>/pictures-found`. It dates every picture (from the catalog, a photo's own date, or the file), turns iPhone `.heic` photos into `.jpg`, and writes `catalog.md` grouped by month. Tell them how many pictures you found per month and where from. It's fine to have none: the page paints its own.

## 2. Gather the year

Ask which sources to read, and help them get each one:

- **Claude (claude.ai):** Settings → Privacy → Export data. The email links to a list of files. Each link works once, so download them one at a time. The one that matters is `conversations`.
- **ChatGPT:** Settings → Data controls → Export data. The email has one zip.
- **Claude Code history:** already on this computer in `~/.claude/projects`. Ask before including it.

Ask which year to read. Default to the current year.

If a working folder for that year already exists with files in `notes/`, a run was started before. Offer to carry on from there instead of starting over.

## 3. Pull out their words

Make a working folder, for example `~/year-in-full-<year>` (create it in step 1 if you collected pictures there first), then run:

```bash
python3 scripts/extract.py --out ~/year-in-full-2026 --year 2026 <export.zip> [<another export.zip>] [--claude-code]
```

This writes `raw/<source>-YYYY-MM.md`, holding only the messages the person typed, with time and chat name. Months too big for one read are split into parts. API keys are replaced with `[key removed]`. It also copies any pictures inside the export into `pictures-found/`. Logs, data dumps, long code blocks and repeated pastes are squeezed out first, so nobody spends tokens on them. Tell the person how many of their messages were found per month, how many pictures, and the token estimate the script prints.

Then ask which plan they're on. On Max, read the whole year in one go. On Pro, say that a full year may run past one usage window, and that nothing is lost if it does: every finished month is saved, and a new session picks up where this one stopped. Offer to read a few months now and the rest later.

## 4. Read every month in full

Start one subagent per file in `raw/`, in parallel, on the Haiku model (in Claude Code, pass `model: "haiku"` to the Agent tool). Reading a month and taking notes with exact quotes is work Haiku does well, and it uses a fraction of the allowance. Keep the stronger model for steps 5 and 6. Pair up very small months (under about 60k characters) into one read. Give each subagent the brief in `references/month-read-brief.md`, with its file paths and output path filled in. Each one writes `notes/<file name>.md`.

Skip any file that already has its notes file: that month was read in an earlier session.

Wait for every read. Don't summarise early, and don't do the reads yourself by skimming.

## 5. Lay the months side by side

Read every notes file yourself. Then, before anything else, merge the people: make one list of everyone in the year, with every name each person goes by (full name, nickname, initials, handle, project or folder names), and read each one as a single thread across all the months. People hide under several names, and an unmerged list hides the biggest relationships of the year. Ask the person if two names might be the same person and the notes can't settle it.

Then follow `references/synthesis-guide.md` to find the patterns that only show up across months. This step is the point of the whole exercise, so take your time over it.

## 6. Build the private page

Copy `assets/page-template.html` into the working folder as `year-in-full.html`, along with `assets/room-stone.webp`, `assets/room-sky.mp4` and `assets/room-sky.jpg`. Those three are the room on the first screen: a stone colonnade with clouds drifting past the arches, and a frame on the floor. Fill in every section marked `<!-- FILL -->`. Keep the person's quotes verbatim, typos included. The numbers at the top of What you made come from `stats.json`, which `extract.py` wrote in step 3; count the things made from the list you build.

The title has to celebrate their year (see the synthesis guide). It's written across the floor of the room.

## 7. Choose the pictures for the frames

The room has a frame for one picture, saved as `frame.jpg` in the working folder. Tapping it opens it large with a quote underneath, which you fill in the template's dialog: their own words that go best with the picture, and the date. Every section after the opening also has a framed picture beside it, saved in a `pictures` folder as `1.jpg`, `2.jpg` and so on, in page order (`.png` and `.webp` work too).

Choose on purpose. A picture earns a frame by belonging to that section, never by being recent or pretty.

1. Run `pictures.py build` again if step 3 added pictures from the export, then read `pictures-found/catalog.md`. Don't open any images yet.
2. For each section, note the dates of its quotes and the projects, people and things it names. Shortlist two or three pictures made in the same weeks, or whose prompt names the same thing. The room's frame gets the shortlist for the deepest pattern.
3. Now look at the shortlisted pictures only, and pick the one that fits best. Use each picture once. If nothing on a shortlist belongs, leave that frame empty.
4. Caption every chosen picture with the link between them, in `data-caption` and `data-date` on the section's opening tag: the date it was made and their own words from that week, like `data-caption="Made the week you wrote &quot;IT WOKE UP WITHOUT ME&quot;" data-date="17 March"`.
5. If frames are still empty and an image tool is connected, offer to make pictures for them: portrait shape, a photograph or a painting with no words in it, drawn from what that section says. Ask before using it, since it may cost them credits.

Any frame still empty gets a painting, made from that section's month and the hour they were usually typing: a winter night for quotes typed at 2am in January, a June dawn for an early-morning pattern. It's captioned to say so. For this to work, every section needs its `data-month`, and the year's numbers block in the template needs `busiest` and `hours` from `stats.json`.

Open the page for them locally.

## 8. Hand it over

Say what was read (sources, message counts, months) and what wasn't, in two or three lines. Point them to the page. Remind them that the page and the `raw/` folder contain their private messages. Never offer to publish either one.
