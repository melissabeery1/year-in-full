# Year in Full

A Claude Code skill that reads your whole year of AI conversations, every message you typed, one month at a time, then lays the months side by side and builds you a private page of what only shows up across the year. Every point comes with your own words and a date.

Made by [Melissa Beery](https://melissaibeery.substack.com/).

## Why

A year-in-review prompt skims. It searches your history by keyword, pulls a few snippets into one window and writes from there, so you get your own projects read back to you. The patterns worth seeing only appear when every month is read in full and then compared. That's slow work, so this skill splits it across helpers: one reader per month, then one pass that looks across all of them.

## No Claude Code? Use the prompt kit

The `kit` folder does the same reading inside the AI you already use, with two prompts and no website. Your export goes only to your own AI, the same company that already has those chats.

1. Download your export (see below).
2. In ChatGPT or Claude, start a new chat, upload the export (Claude, ChatGPT or Gemini, it can read any of them), and paste `kit/1-read-my-year.md`. It sorts your year into months with code, then reads one month each time you say "next" and saves notes.md. In Claude, turn on code execution and file creation in Settings first.
3. Start another chat, upload notes.md, and paste `kit/2-build-my-page.md`. It lays the months side by side, builds year-in-full.html, and gives you one picture for the frame: one it makes from your year, or one of your own it picks out.
4. Save year-in-full.html and frame.jpg in the `kit` folder, next to room-stone.webp, room-sky.mp4 and room-sky.jpg, and open the page. Clouds drift past the arches, your picture stands in the frame, and tapping it opens it large with your quote underneath.

A full year is a lot of "next"s, roughly one per month. If a chat runs out of room, the prompt tells you how to carry on in a new one.

## What you need

- [Claude Code](https://claude.com/claude-code). It was built and tested there.
- Your data export from **Claude** (claude.ai → Settings → Privacy → Export data) and/or **ChatGPT** (Settings → Data controls → Export data). Claude's export email gives you a list of one-use links: download them one at a time. The one you need is `conversations`.
- Optional: your Claude Code history, which is already on your computer.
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

> Read my year in full. My Claude export is in ~/Downloads/conversations-000.zip.

It will ask which sources and which year, pull out your words, start one reader per month, wait for them all, then build `year-in-full.html` in a working folder and open it.

## What it costs

It's heavy on purpose. A full year of about 13,000 messages took roughly five million tokens across 17 readers. A Max plan handles that. On Pro, run a few months at a time.

## Privacy

The skill extracts only the messages you typed and scrubs anything that looks like an API key. Claude reads those messages to write your page, the same as in any chat. The skill never uploads or publishes anything, and the page and the `raw/` folder are saved on your computer. They contain your private messages, so keep them to yourself.

## What's inside

- `SKILL.md`: the steps Claude follows
- `scripts/extract.py`: pulls your words out of Claude, ChatGPT and Claude Code history, one file per month
- `references/month-read-brief.md`: what each month's reader looks for
- `references/synthesis-guide.md`: how the months get compared, and the standard a pattern has to meet
- `assets/`: the private page template and its room (the stone colonnade, the cloud film and its still)
- `kit/`: the two prompts, the page template, and the room (the stone colonnade, the cloud film and its still), for any AI
