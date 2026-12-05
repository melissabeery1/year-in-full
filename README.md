# Year in Full

**Private by design: your page is saved on your computer, and Year in Full never sends it anywhere.** Your year with AI, read in full.

- Your page is a file on your computer. It's never uploaded, published or shared, there's no link to it, it works with your Wi-Fi off, and it can't load anything from the internet.
- Nothing comes to me. No servers, no sign-up, no tracking, no analytics.
- Claude reads your messages, and looks at the pictures it picks, to write the page, the same as any chat with Claude. [Anthropic's data policies](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data) apply, as they do to all your Claude chats.
- It opens only the export file you hand it, never searches your folders, and only uses pictures an AI made for you.
- Your working folder has your messages and notes in it. Keep it or delete it, it's yours.

A Claude Code skill that reads your whole year of AI conversations, every message you typed, one month at a time, then lays the months side by side and builds you a private page of what only shows up across the year. Every point comes with your own words and a date.

<img src="docs/year-in-full-clip.gif" alt="The Year in Full clip: recap notifications pile up, then your year opens in a stone room and scrolls through, every section beside a framed picture" width="100%">

*The page in the clip is an invented year. No real person's messages are in it.*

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
- Optional: pictures you made with AI. If Runway, Higgsfield, Krea or OpenArt is connected to Claude Code, it asks before looking, and stays out of them unless you say yes. Then it takes only pictures you made there that year. Pictures ChatGPT made in your chats come with your export.
- Python 3. On a Mac, if `python3 --version` asks to install the command line developer tools, say yes.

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

It asks three things up front in one go: which year, your plan, and your pictures (choose them for you, show you first, stay out of your image accounts, or paintings only). If you didn't drag in your export, it asks for that too. Then it runs without stopping. It gathers the pictures you made with AI, pulls out your words, tells you roughly how many tokens the read will take, starts one reader per month, waits for them all, then builds `year-in-full.html` in a working folder, chooses a picture for every frame, and opens it.

## What it costs

It reads everything on purpose, so it's never small, but it's built to be light where it can be. Before any reading starts, logs, code, data dumps and repeated pastes are squeezed out on your computer, and the script prints an estimate. In my test, a year of about 7,200 messages came out at roughly 0.8 million tokens and took about 15 to 20 minutes in Claude Code on a Max plan, pictures included. Yours will vary with how much you wrote. The month reads run on Haiku, which uses a fraction of a plan's allowance, and the stronger model only does the final comparison and writes the page.

On Pro, a full year may not fit in one usage window, and that's fine. Every finished month is saved, so a new session picks up where the last one stopped.

## Privacy

Year in Full is a tool you run yourself. There's no server behind it, and nothing you make with it comes to me.

- **Claude reads your words.** On your computer, the skill pulls out only the messages you typed and scrubs keys, passwords and card numbers, as best it can. Claude reads those to write your page, under [Anthropic's data policies](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data), the same as any chat.
- **It asks first.** A short notice opens the run, and it stays out of your image accounts unless you say yes.
- **Your page stays on your computer.** So does the working folder, and the page can't load anything from the internet.
- **Other people are in your chats too.** Your history may include an employer's or client's work, and things about the people in your life. Think about that before you run it.

Where your words go step by step, what it never opens, how to delete everything and what it can't promise: [PRIVACY.md](PRIVACY.md). How it's tested, and which safeguards depend on Claude following instructions: [TESTING.md](TESTING.md). Found a problem? [SECURITY.md](SECURITY.md), and never attach your export, notes or page to an issue.

## No Claude Code? Two ways in the chat app you already use

### Year in Brief: quick, and no export at all

Your AI looks through the chats it already keeps, month by month, and takes notes in your own words. Nothing is downloaded or uploaded, and nothing goes to anyone new. It skims, the way recaps do, but it skims every month and only quotes words it can actually see. It works best in Claude with searching past chats turned on. A year takes about ten minutes to read, over three or four "next"s, and about ten more to build the page. Chats inside Claude Projects aren't included. ChatGPT works from its memory of your chats, which is thinner and rarely has your exact words.

1. Start a new chat outside any project, and paste `kit/year-in-brief.md`. It goes through your year and gives you notes.md.
2. Start another chat, upload notes.md (and any pictures, as in step 3 below), and paste `kit/2-build-my-page.md`. Your page says "in brief" at the top, so you always know which read it was.
3. Save and open the page as in step 4 below.

### The prompt kit: the full read, slower

The `kit` folder does the same reading inside the AI you already use, with two prompts and no website. It's slower, and it works differently on privacy: you upload the whole export, the AI's replies included, to that AI. Upload it to the company that made it (your ChatGPT export to ChatGPT, your Claude export to Claude) and no one new gets it. Upload it anywhere else and a second company does. Their policies: [ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt), [Claude](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data).

1. Download your export (see below).
2. In ChatGPT or Claude, start a new chat, upload the export (Claude or ChatGPT), and paste `kit/1-read-my-year.md`. It sorts your year into months with code, then reads one month each time you say "next" and saves notes.md. In Claude, turn on code execution and file creation in Settings first.
3. Start another chat. If you made pictures with AI this year, upload your favourites first, with the date at the start of each file name, like `2026-03-17 board.jpg`. Only pictures an AI made, no personal photos. Then upload notes.md and paste `kit/2-build-my-page.md`. It lays the months side by side, builds year-in-full.html, and picks a picture for every frame by matching its date and subject to each section.
4. Save year-in-full.html, frame.jpg and the pictures folder in the `kit` folder, next to room-stone.webp, room-sky.mp4, room-sky.jpg and the fonts folder, and open the page. If you cloned this repo, copy the `kit` folder somewhere of your own first, so your year never sits inside a git folder. Clouds drift past the arches, your picture stands in the room's frame, and every section has a framed picture beside it. Tap one to open it large.

No pictures is fine. Any empty frame gets a painting made from that section's month and the hour you usually typed: a winter night for words you wrote at 2am in January.

Gemini exports aren't supported for now. The kit reads Claude and ChatGPT exports only.

A full year is a lot of "next"s, roughly one per month. If a chat runs out of room, the prompt tells you how to carry on in a new one.

## What's inside

- `SKILL.md`: the steps Claude follows
- `scripts/extract.py`: pulls your words out of Claude, ChatGPT and Claude Code history, one file per month, scrubs keys and passwords, copies out the pictures the AI made in your chats, and counts your year (words, days, your longest run)
- `scripts/pictures.py`: dates every picture you have and keeps a catalog by month, so each frame gets one chosen on purpose
- `scripts/check_page.py`: checks the finished page adds nothing that could run or reach the internet
- `references/month-read-brief.md`: what each month's reader looks for
- `references/synthesis-guide.md`: how the months get compared, and the standard a pattern has to meet
- `assets/`: the private page template, its room (the stone colonnade, the cloud film and its still) and its fonts, bundled so the page works offline
- `kit/`: the two prompts, Year in Brief, the page template, and the room (the stone colonnade, the cloud film and its still), for any AI
- `tests/`: checks the scripts and the page against invented data. Results are in [TESTING.md](TESTING.md)
- `PRIVACY.md`, `SECURITY.md`, `TESTING.md`: where your words go, how to report a problem, and what's been tested

## The small print

Year in Full is a free, experimental reflection made from your own words. Its page is written by AI and can get things wrong. It isn't a psychological assessment, or medical, legal or financial advice. More in [PRIVACY.md](PRIVACY.md#what-year-in-full-doesnt-promise).

The code and the prompts are MIT licensed. Melissa's name, her portrait and the demo clip aren't part of that license. The fonts come with their own Open Font License files.
