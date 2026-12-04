# Year in Full

**Private by design: it runs on your computer, and your page never leaves it.** Your year with AI, read in full.

- Your page is a file on your computer. It's never uploaded, published or shared, there's no link to it, and it works with your Wi-Fi off.
- Nothing comes to me. No sign-up, no tracking, no analytics.
- Claude reads your messages to write the page, the same as any chat with Claude. Nothing else does.
- It opens only the export file you hand it, never searches your folders, and only uses pictures an AI made for you.
- Your working folder holds your raw messages. Keep it or delete it, it's yours.

A Claude Code skill that reads your whole year of AI conversations, every message you typed, one month at a time, then lays the months side by side and builds you a private page of what only shows up across the year. Every point comes with your own words and a date.

<img src="docs/year-in-full-clip.gif" alt="The Year in Full clip: recap notifications pile up, then your year opens in a stone room and scrolls through, every section beside a framed picture" width="100%">

<img src="docs/melissa.png" alt="Melissa Beery" width="220" align="left">

**Built by [Melissa Beery](https://melissabeery.com/) in two days, with Claude.** Melissa has spent 20+ years in animation and VFX, working at the likes of DreamWorks, Marvel and Netflix, and has been producing film and television since 2017. One early December day, three year-in-review recaps landed on her phone, each a reflection of a specific focus. Knowing none of them would be nearly as insightful as auditing her own working history with Claude, she decided to create a custom recap reflecting on the year. She presents it to you here as Year in Full.

**More from Melissa:** [melissabeery.com](https://melissabeery.com) · [her Substack](https://melissaibeery.substack.com)

<br clear="left">

## Why run Year in Full

A year-in-review prompt skims. It searches your history by keyword, pulls a few snippets into one window and writes from there, so you get your own projects read back to you. The patterns worth seeing only appear when every month is read in full and then compared. That's slow work, so this skill splits it across helpers: one reader per month, then one pass that looks across all of them.

## What you need

- [Claude Code](https://claude.com/claude-code). It was built and tested there.
- Your data export from **Claude** (claude.ai → Settings → Privacy → Export data) and/or **ChatGPT** (Settings → Data controls → Export data). Claude's export email gives you a list of one-use links: download them one at a time. The one you need is `conversations`.
- Optional: your Claude Code history, which is already on your computer.
- Optional: pictures you made with AI. If Runway, Higgsfield, Krea or OpenArt is connected to Claude Code, it finds what you made there, and pictures ChatGPT made in your chats come with your export.
- Python 3 (already on a Mac).

## Install

Download [the zip](https://github.com/melissabeery1/year-in-full/archive/refs/heads/main.zip) and unzip it, or clone this repo:

```bash
git clone https://github.com/melissabeery1/year-in-full.git
```

Then copy the skill folder into your Claude Code skills:

```bash
cp -R year-in-full/year-in-full ~/.claude/skills/
```

The zip unzips into a folder called `year-in-full-main`. From the folder you unzipped it in, copy the skill with:

```bash
cp -R year-in-full-main/year-in-full ~/.claude/skills/
```

## Run

Open Claude Code and say something like:

> Read my year in full. My export is [drag your export file into the chat here].

It asks three things up front in one go: which year, your plan, and whether to choose your pictures for you or show you first. If you didn't drag in your export, it asks for that too. Then it runs without stopping. It gathers the pictures you made with AI, pulls out your words, tells you roughly how many tokens the read will take, starts one reader per month, waits for them all, then builds `year-in-full.html` in a working folder, chooses a picture for every frame, and opens it.

## What it costs

It reads everything on purpose, so it's never small, but it's built to be light where it can be. Before any reading starts, logs, code, data dumps and repeated pastes are squeezed out on your computer, and the script prints an estimate. A year of about 7,200 messages came out at roughly 0.8 million tokens, and a fresh run takes about 15 to 20 minutes in Claude Code on a Max plan, pictures included. The month reads run on Haiku, which uses a fraction of a plan's allowance, and the stronger model only does the final comparison and writes the page.

On Pro, a full year may not fit in one usage window, and that's fine. Every finished month is saved, so a new session picks up where the last one stopped.

## Privacy

The skill extracts only the messages you typed and scrubs anything that looks like an API key. Claude reads those messages to write your page, the same as in any chat. It opens only the export file you hand it and never looks through your folders. The skill never uploads or publishes anything, and the page, your pictures and the `raw/` folder are saved on your computer. In image tools it only lists and downloads what you already made, and it asks before making anything new, since that can cost credits. It only uses pictures an AI made for you, from your image accounts or your chats. It never searches your folders, skips photos you uploaded to a chat, and lists every picture it picked when it hands the page over, so you can swap or drop any. Choose "Show me first" at the start if you'd rather see them before they go on the page. They contain your private messages, so keep them to yourself.

## No Claude Code? Use the prompt kit

The `kit` folder does the same reading inside the AI you already use, with two prompts and no website. Your export goes only to your own AI, the same company that already has those chats.

1. Download your export (see below).
2. In ChatGPT or Claude, start a new chat, upload the export (Claude or ChatGPT), and paste `kit/1-read-my-year.md`. It sorts your year into months with code, then reads one month each time you say "next" and saves notes.md. In Claude, turn on code execution and file creation in Settings first.
3. Start another chat. If you made pictures with AI this year, upload your favourites first, with the date at the start of each file name, like `2026-03-17 board.jpg`. Only pictures an AI made, no personal photos. Then upload notes.md and paste `kit/2-build-my-page.md`. It lays the months side by side, builds year-in-full.html, and picks a picture for every frame by matching its date and subject to each section.
4. Save year-in-full.html, frame.jpg and the pictures folder in the `kit` folder, next to room-stone.webp, room-sky.mp4, room-sky.jpg and the fonts folder, and open the page. Clouds drift past the arches, your picture stands in the room's frame, and every section has a framed picture beside it. Tap one to open it large.

No pictures is fine. Any empty frame gets a painting made from that section's month and the hour you usually typed: a winter night for words you wrote at 2am in January.

Gemini exports aren't supported for now. The kit reads Claude and ChatGPT exports only.

A full year is a lot of "next"s, roughly one per month. If a chat runs out of room, the prompt tells you how to carry on in a new one.

## What's inside

- `SKILL.md`: the steps Claude follows
- `scripts/extract.py`: pulls your words out of Claude, ChatGPT and Claude Code history, one file per month, copies out any pictures in the export, and counts your year (words, days, your longest run)
- `scripts/pictures.py`: dates every picture you have and keeps a catalog by month, so each frame gets one chosen on purpose
- `references/month-read-brief.md`: what each month's reader looks for
- `references/synthesis-guide.md`: how the months get compared, and the standard a pattern has to meet
- `assets/`: the private page template, its room (the stone colonnade, the cloud film and its still) and its fonts, bundled so the page works offline
- `kit/`: the two prompts, the page template, and the room (the stone colonnade, the cloud film and its still), for any AI
