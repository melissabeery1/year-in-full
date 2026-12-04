#!/usr/bin/env python3
"""Writes 2-build-my-page.md: the instructions below plus the page template, so the two never drift apart."""
import os
here = os.path.dirname(os.path.abspath(__file__))
template = open(os.path.join(here, 'page-template.html')).read()

PROMPT = '''# Prompt 2: Build my page

Start a new chat, upload notes.md from the first prompt, then copy everything below the line and paste it in. Use the strongest model you have for this one.

---

I've uploaded notes.md: notes on every message I typed to my AI this year, read one month at a time. Lay the months side by side, find what only shows up across the whole year, and build me a private page of it. It's for my eyes only.

FIRST, MERGE THE PEOPLE
Make one list of everyone in the notes, with every name each person goes by (full name, nickname, initials, handle, project or folder names). People hide under several names, and someone who appears in five months under five names may be the biggest story of my year. Read each important person as one thread, from first mention to last.

WHAT COUNTS AS A PATTERN
A pattern needs three or more receipts from at least two different months. A receipt is my own words, verbatim, with a date, or a quote set against something I did. Each pattern gets one sentence that could only be about me.

WHERE TO LOOK
How I describe myself against what I actually did. What I keep circling without naming it. What I build for other people and haven't built for myself. Relationships across the year. The rule I repeat most, and what it protects. Questions I asked over and over in different words. Inner shifts, with both ends dated. What sat underneath the work: a job ending, a move, a loss, an anniversary.

KEEP THE WORK
List everything I made, month by month, with the line where I was happiest about it. Leave nothing out because it seems small.

TONE
A coach, never a critic. Tell the truth kindly. No diagnosis, no personality types, no grades, no advice about how I should have lived. Don't write about how I use AI, but do write about what I made with it. Leave out anything that would only hurt.

THE TITLE
The page is named after my year. Make it a celebration: 2 to 4 words taken from something I made, loved or said with joy, the kind of title I'd be proud to show someone. Never a put-down, never a self-deprecating line of mine, and never a line where I made myself small, even if it's my own words. Read it out loud before you use it: no double meanings and no innuendo.

WRITING
Plain words, written to me as "you". No em dashes. Keep my quotes exactly as I wrote them, typos included.

THE PAGE
Fill in the template below to make one HTML file called year-in-full.html.
- Copy the template exactly: every line of the style block and both scripts, the fonts, the colours and the class names. Change only what each FILL comment asks for, then delete the FILL comments.
- Repeat the example blocks as many times as you need, and delete the examples you don't use. If a section has nothing true to say, like the practical things block, delete it.
- Leave room-stone.webp, room-sky.mp4, room-sky.jpg and frame.jpg exactly as they are. Don't add any other pictures, links or scripts.
- Repeat the example blocks only as many times as the notes support. A short year can have fewer patterns than the template suggests, so don't pad it.
- Show me the page if you can, then give me year-in-full.html to download.

THE PICTURE IN THE FRAME
The page has a frame in the room for one picture, and it opens large with a quote underneath.
- If you can make images, make one picture from the deepest pattern on the page. Make it a photograph or a painting, portrait shape (3 by 4), with no words in it. Give it to me as frame.jpg.
- If you can't make images, choose one picture from my year. If my export has my images in it, pick the one that best fits the deepest pattern and give it to me as frame.jpg. If it doesn't, tell me which picture to look for and to save it as frame.jpg.
- Fill the quote under it with my own words from the notes that go best with the picture, and its date.

When it's done, remind me to save year-in-full.html and frame.jpg in my Year in Full kit folder, next to room-stone.webp and the two room-sky files, and to open the page from there. The clouds move behind the arches, and the picture sits in the frame.

THE TEMPLATE

```html
''' + template.rstrip() + '''
```
'''
open(os.path.join(here, '2-build-my-page.md'), 'w').write(PROMPT)
print('2-build-my-page.md', len(PROMPT) // 1000, 'KB')
