# Privacy

Year in Full is a tool you run yourself. I don't run a server for it, and nothing you make with it comes to me. I can't see your export, your notes or your page, and nothing in the project collects them.

## The short version

- Your words are read by the AI you choose: Claude, if you use the skill. Its company's policies apply, the same as any chat.
- Year in Brief needs no export at all: your AI reads the chats it already keeps.
- Your page and working files are saved on your computer. Year in Full never sends them anywhere.
- No servers, no sign-up, no tracking, no analytics.
- Keys, passwords and card numbers are scrubbed on your computer before Claude reads anything. That's best effort, and names and personal details stay in.
- Your chats may include other people's information and your employer's or clients' work. Think about that before you run it.

## Where your words go: the Claude Code skill

1. **Your export, on your computer.** The skill opens only the file you hand it.
2. **Pulled out and scrubbed, on your computer.** `scripts/extract.py` keeps only the messages you typed in the year you chose, replaces keys, tokens, passwords, logins in links, card numbers and US social security numbers, and writes one file per month into your working folder.
3. **Read by Claude.** Claude reads those month files, writes notes on them and builds the page. It also looks at the pictures it picks for the frames. This happens on Anthropic's servers under [Anthropic's data policies](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data), the same as any chat with Claude.
4. **Saved on your computer.** The notes, the page and its pictures go into your working folder. The page loads nothing from the internet.
5. **Nothing comes to me.** There's no Year in Full server to send anything to.

## Where your words go: the prompt kit

1. **You upload your whole export to the AI you choose,** the AI's replies included. Nothing is scrubbed before that upload: the kit asks the AI to scrub keys and passwords after it already has the file.
2. **That AI reads it** under its company's policies: [ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt), [Claude](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data). Upload your export to the company that made it (your ChatGPT export to ChatGPT, your Claude export to Claude) and no one new gets it. Upload it anywhere else and a second company does.
3. **You download notes.md and the page,** and they live on your computer from then on.

## Where your words go: Year in Brief

1. **Nothing is downloaded or uploaded.** Your AI reads the chats it already keeps, under its company's usual policies: [Claude](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data), [ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt).
2. **No one new gets anything.** There's no export file, and no working folder of raw messages on your computer.
3. **Only your chat history.** The prompt tells the AI to look only through your past chats with it, and never through connected email, calendars, documents, drives or any other service.
4. **There's no scrub on your computer,** because nothing passes through it. The prompt tells the AI never to copy a password, key or card number into the notes.
5. **You download notes.md and the page,** and they live on your computer from then on.

## What it opens, and what it never opens

- **It opens** the export file you hand it, and, only if you say yes at the start, Runway, Higgsfield, Krea or OpenArt, to list pictures you made there that year.
- **It never opens** your folders (Downloads, Desktop, your photo library), Google Drive, Gmail, Dropbox, or any mail, storage, document or social tool, even if it's connected.
- **It never uses** photos you uploaded to a chat, uploads or reference images in your image accounts, or pictures from an earlier run.
- **It never makes** new pictures during the run, since that can cost credits. If frames are left empty, it may offer afterwards.

## Permissions

Claude Code asks before it runs the scripts and reads or writes your working folder. Approve those the way you would for any task, and keep Claude Code's permission checks switched on. The image accounts need your yes at the start. Saying "just go" leaves them unopened.

## What stays on your computer, and how to remove it

Everything is in one working folder in your home folder, `year-in-full-<year>`:

- the page and its pictures
- `raw/`: your messages, one file per month
- `notes/`: the notes on each month
- `stats.json`: your year in numbers
- `pictures-found/`: the pictures it gathered
- `older-run-...`: anything set aside from an earlier run

Only your user account on the computer can open it, so other people who use the same computer can't. It sits outside Desktop and Documents, which iCloud can sync. Other backup or sync apps may still copy it, depending on how you've set them up. To delete it, move the folder to the Trash (in Finder, Go > Home). That doesn't change what Anthropic or OpenAI already keep of your chats: delete chats in their apps, under their policies.

## What the scrub can and can't do

It replaces text that looks like a key, token, password, login in a link, private key, card number or US social security number. It can't catch a password written as an ordinary word, a client's name, an address, a health detail or anything else that reads like a normal sentence. Names and personal details stay in on purpose, because they're your year.

## Other people's information

Your chats may include confidential work for an employer or client, and things about friends, family and colleagues. Claude reads all of it. If you're not free to put some of it through an AI again, delete those chats in the app before you export, or don't run Year in Full on that export.

## Your page

The page is private and opens offline. It can't load anything from the internet, so nothing in it can send your words anywhere. It keeps sensitive things like health, money and disputes general, and the hand-over tells you what it left out. Read it before you show it to anyone.

## What Year in Full doesn't promise

- It's a free, experimental creative tool, shared as is under the [MIT license](LICENSE).
- Its page is written by AI and can get things wrong, miss things or read them differently than you would.
- It isn't a psychological assessment, or medical, legal or financial advice.
- The scrub can't promise to catch every sensitive detail.
- It can't control what AI companies keep, or what your own backup and sync apps copy.
- You're responsible for having the right to put your material through an AI, and for checking the page before you share it.

## Reporting a problem

See [SECURITY.md](SECURITY.md). Never put your export, notes, page or a screenshot of them in a GitHub issue.
