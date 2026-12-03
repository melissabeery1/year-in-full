# Year in Full

A Claude Code skill that reads your whole year of AI conversations, every message you typed, one month at a time, then lays the months side by side and builds you a private page of what only shows up across the year. Every point comes with your own words and a date.

Made by [Melissa Beery](https://melissaibeery.substack.com/).

## Why

A year-in-review prompt skims. It searches your history by keyword, pulls a few snippets into one window and writes from there, so you get your own projects read back to you. The patterns worth seeing only appear when every month is read in full and then compared. That's slow work, so this skill splits it across helpers: one reader per month, then one pass that looks across all of them.

## What you need

- [Claude Code](https://claude.com/claude-code). It was built and tested there.
- Your data export from **Claude** (claude.ai → Settings → Privacy → Export data) and/or **ChatGPT** (Settings → Data controls → Export data). Claude's export email gives you a list of one-use links: download them one at a time. The one you need is `conversations`.
- Optional: your Claude Code history, which is already on your computer.
- Python 3 (already on a Mac).

## Install

Download [year-in-full.zip](https://melissabeery.com/year-in-full.zip) and unzip it, or clone this repo:

```bash
git clone https://github.com/melissabeery1/year-in-full.git
```

Then copy the skill folder into your Claude Code skills:

```bash
cp -R year-in-full/year-in-full ~/.claude/skills/
```

The zip unzips into the same `year-in-full` folder, so the same command works from the folder you unzipped it in.

## Run

Open Claude Code and say something like:

> Read my year in full. My Claude export is in ~/Downloads/conversations-000.zip.

It will ask which sources and which year, pull out your words, start one reader per month, wait for them all, then build `year-in-full.html` in a working folder and open it.

## What it costs

It's heavy on purpose. A full year of about 13,000 messages took roughly five million tokens across 17 readers. A Max plan handles that. On Pro, run a few months at a time.

## Privacy

Everything stays on your computer. The skill only extracts the messages you typed, scrubs anything that looks like an API key, and never uploads or publishes anything. The page and the `raw/` folder hold your private messages, so keep them to yourself.

## What's inside

- `SKILL.md`: the steps Claude follows
- `scripts/extract.py`: pulls your words out of Claude, ChatGPT and Claude Code history, one file per month
- `references/month-read-brief.md`: what each month's reader looks for
- `references/synthesis-guide.md`: how the months get compared, and the standard a pattern has to meet
- `assets/page-template.html`: the private page
