# Prompt 2: Build my page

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
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Year in Full</title>
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400;0,6..96,500;1,6..96,400&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&display=swap">
<style>
:root{
  --bg:#1a1418;--bg2:#221a20;--ink:#f3ece4;--soft:#d9cdc4;--brass:#e7cfa6;--line:rgba(231,207,166,.22);
  --d:Didot,"Bodoni Moda","Bodoni 72",Georgia,serif;--t:"Newsreader",Georgia,serif;
  --pad:clamp(16px,5vw,96px);--gap:clamp(24px,3.5vw,72px)
}
*{margin:0;padding:0;box-sizing:border-box}
html{background:var(--bg)}
body{background:var(--bg);color:var(--ink);font-family:var(--t);font-size:clamp(18px,1.25vw,22px);line-height:1.6;-webkit-font-smoothing:antialiased}
.lab{font-family:var(--d);font-size:clamp(12px,.9vw,15px);letter-spacing:.24em;text-transform:uppercase;color:var(--brass)}
.hero{position:relative;height:100vh;height:100svh;min-height:560px;overflow:hidden;background:linear-gradient(to bottom,#3b3450,#8a6a86 45%,#c99a8e 70%,#2a1f27)}
.stage{position:absolute;left:0;top:0;transform-origin:0 0}
.stage>*{position:absolute}
.stage .sky,.stage .sky2{left:0;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}
.stage .sky{top:6%;clip-path:inset(0 0 33.8% 0)}
.stage .sky2{top:29.5%;transform:scaleY(-1);filter:brightness(.92) saturate(.9)}
.stage .pic,.stage .refl{left:0;top:0;transform-origin:0 0;object-fit:cover;object-position:50% 40%}
.stage .stone{left:0;top:0;width:100%;height:100%}
.hero .hit{background:none;border:0;cursor:zoom-in;padding:0;appearance:none}
.hero .in{position:absolute;left:var(--pad);right:var(--pad);bottom:clamp(18px,3.4vh,48px);z-index:2;transition:color .4s}
.hero.lit .in{color:#241a21}
.nopic .hero .hit{display:none}
.stage .refl{opacity:.9}
@media (max-width:600px){.hero .toprow span+span{display:none}}
.hero.lit .in .lab{color:#2b2024;font-weight:500;font-size:clamp(13px,1.05vw,18px);letter-spacing:.2em}
.hero h1{font-family:var(--d);font-weight:400;font-size:clamp(44px,7.6vw,190px);line-height:.95;letter-spacing:.01em;text-transform:uppercase;white-space:nowrap;margin-top:10px}
.big{border:0;padding:0;background:transparent;max-width:none;max-height:none;width:100vw;height:100vh;margin:0}
.big::backdrop{background:rgba(12,8,12,.92)}
.big[open]{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;padding:var(--pad)}
.big img{max-width:100%;max-height:72vh;object-fit:contain;box-shadow:0 30px 80px rgba(0,0,0,.5)}
.big .q{font-family:var(--d);font-style:italic;font-size:clamp(24px,2.2vw,40px);line-height:1.25;color:var(--ink);text-align:center}
.big .d{font-family:var(--d);font-size:clamp(12px,.9vw,15px);letter-spacing:.24em;text-transform:uppercase;color:var(--brass)}
.big .x{position:absolute;top:18px;right:22px;background:none;border:0;color:var(--soft);font:inherit;font-size:30px;cursor:pointer}
.hero .toprow{display:flex;justify-content:space-between;gap:16px}
@media (min-width:821px){.short.c2,.shift.c2{grid-template-columns:1fr 1fr}}
.intro{padding-top:clamp(28px,3vw,56px)}
.intro .grid2{font-size:clamp(19px,1.45vw,26px);color:var(--soft)}
section{padding:clamp(56px,7vw,130px) var(--pad);border-top:1px solid var(--line)}
.sec-head{display:flex;justify-content:space-between;align-items:baseline;gap:16px;margin-bottom:clamp(28px,3vw,52px)}
h2{font-family:var(--d);font-weight:400;font-size:clamp(40px,5vw,96px);line-height:1}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:var(--gap)}
.read p+p{margin-top:.8em}
.short{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(18px,2vw,34px) var(--gap)}
.short div{border-top:1px solid var(--line);padding-top:14px;font-family:var(--d);font-style:italic;font-size:clamp(22px,1.7vw,32px);line-height:1.25}
.short span{display:block;font-family:var(--t);font-style:normal;font-size:clamp(16px,1vw,19px);color:var(--soft);margin-top:8px;line-height:1.5}
.tl{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(18px,2vw,34px) var(--gap)}
.tl div{border-top:1px solid var(--line);padding-top:12px}
.tl b{display:block;font-family:var(--d);font-weight:400;font-size:clamp(12px,.85vw,14px);letter-spacing:.2em;text-transform:uppercase;color:var(--brass);margin-bottom:4px}
.tl p{font-size:clamp(17px,1.1vw,20px);color:var(--soft);line-height:1.5}
.pat{padding:clamp(56px,6vw,110px) var(--pad);border-top:1px solid var(--line)}
.pat:nth-of-type(even){background:var(--bg2)}
.pat .num{font-family:var(--d);font-style:italic;font-size:clamp(28px,2.4vw,44px);color:var(--brass)}
.pat h3{font-family:var(--d);font-style:italic;font-weight:400;font-size:clamp(34px,3.8vw,74px);line-height:1.08;margin:10px 0 clamp(28px,3vw,48px)}
.pat .body{display:grid;grid-template-columns:1fr 1fr;gap:var(--gap)}
.pat .see p+p{margin-top:.8em}
.rc{list-style:none;border-left:1px solid var(--line);padding-left:clamp(18px,2vw,32px)}
.rc li{padding:0 0 16px;display:flex;flex-direction:column}
.rc li b{display:block;font-family:var(--d);font-weight:400;font-size:clamp(12px,.85vw,14px);letter-spacing:.2em;text-transform:uppercase;color:var(--brass);margin-bottom:2px}
.rc i{font-style:italic}
.shift{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gap)}
.shift div{border-top:1px solid var(--line);padding-top:14px}
.shift h4{font-family:var(--d);font-weight:400;font-style:italic;font-size:clamp(24px,1.8vw,34px);line-height:1.15;margin-bottom:10px}
.shift p{font-size:clamp(17px,1.1vw,20px);color:var(--soft)}
.lines{display:grid;grid-template-columns:1fr 1fr;gap:clamp(20px,2vw,36px) var(--gap)}
.lines div{font-family:var(--d);font-style:italic;font-size:clamp(24px,2vw,38px);line-height:1.22;border-top:1px solid var(--line);padding-top:14px}
.lines span{display:block;font-family:var(--d);font-style:normal;font-size:clamp(12px,.85vw,14px);letter-spacing:.2em;text-transform:uppercase;color:var(--brass);margin-top:10px}
.closing{padding:clamp(70px,9vw,160px) var(--pad);border-top:1px solid var(--line)}
.closing p.big{font-family:var(--d);font-weight:400;font-size:clamp(32px,3.6vw,68px);line-height:1.18}
.closing .grid2{margin-top:clamp(36px,4vw,64px)}
.small{font-size:clamp(16px,1vw,18px);color:var(--soft)}
footer{padding:28px var(--pad) 48px;border-top:1px solid var(--line);display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
.made-intro{font-size:clamp(19px,1.45vw,26px);color:var(--soft);margin-bottom:clamp(28px,3vw,52px)}
.made{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(30px,3vw,56px) var(--gap)}
.made>div{border-top:1px solid var(--line);padding-top:14px;display:flex;flex-direction:column}
.made b{display:block;font-family:var(--d);font-weight:400;font-size:clamp(12px,.85vw,14px);letter-spacing:.2em;text-transform:uppercase;color:var(--brass);margin-bottom:8px}
.made ul{list-style:none;margin:0 0 18px}
.made li{font-size:clamp(17px,1.1vw,20px);color:var(--soft);line-height:1.5;padding:3px 0}
.made li em{font-style:normal;color:var(--ink)}
.made .joy{margin-top:auto;display:flex;flex-direction:column;font-family:var(--d);font-style:italic;font-size:clamp(21px,1.5vw,28px);line-height:1.25}
.made .joy .d{display:block;font-family:var(--d);font-style:normal;font-size:clamp(12px,.85vw,14px);letter-spacing:.2em;text-transform:uppercase;color:var(--brass);margin-top:8px}
@media (max-width:820px){.made,.grid2,.short,.pat .body,.lines,.shift,.tl{grid-template-columns:1fr}}
@media (min-width:821px) and (max-width:1200px){.made,.shift,.short,.tl{grid-template-columns:1fr 1fr}}
</style>
<script>window.YIF_EMPTY="data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%20600%20800%27%3E%3Cdefs%3E%3CradialGradient%20id%3D%27g%27%20cx%3D%2750%25%27%20cy%3D%2745%25%27%20r%3D%2775%25%27%3E%3Cstop%20offset%3D%270%27%20stop-color%3D%27%23f4ede2%27/%3E%3Cstop%20offset%3D%271%27%20stop-color%3D%27%23ddd2c2%27/%3E%3C/radialGradient%3E%3C/defs%3E%3Crect%20width%3D%27600%27%20height%3D%27800%27%20fill%3D%27url%28%23g%29%27/%3E%3Ctext%20x%3D%27300%27%20y%3D%27392%27%20text-anchor%3D%27middle%27%20font-family%3D%27Didot%2CBodoni%2072%2CGeorgia%2Cserif%27%20font-size%3D%2734%27%20letter-spacing%3D%279%27%20fill%3D%27%238a7a68%27%3EYOUR%20PICTURE%3C/text%3E%3Ctext%20x%3D%27300%27%20y%3D%27440%27%20text-anchor%3D%27middle%27%20font-family%3D%27Georgia%2Cserif%27%20font-style%3D%27italic%27%20font-size%3D%2724%27%20fill%3D%27%239a8a78%27%3Esave%20it%20as%20frame.jpg%3C/text%3E%3C/svg%3E";</script>
</head>
<body>

<header class="hero" id="hero">
  <div class="stage" id="stage" aria-hidden="true">
    <video class="sky2" src="room-sky.mp4" poster="room-sky.jpg" autoplay muted loop playsinline></video>
    <video class="sky" src="room-sky.mp4" poster="room-sky.jpg" autoplay muted loop playsinline></video>
    <img class="refl" src="frame.jpg" alt="" onerror="this.onerror=null;this.src=window.YIF_EMPTY;this.closest('.hero,dialog')&&document.documentElement.classList.add('nopic')">
    <img class="pic" src="frame.jpg" alt="" onerror="this.onerror=null;this.src=window.YIF_EMPTY;this.closest('.hero,dialog')&&document.documentElement.classList.add('nopic')">
    <img class="stone" src="room-stone.webp" alt="">
  </div>
  <button class="hit" id="hit" type="button" aria-label="See the picture in the frame, large"></button>
  <div class="in">
    <div class="toprow"><span class="lab">Your year, read in full &middot; <!-- FILL: year --></span><span class="lab">Tap the picture</span></div>
    <h1><!-- FILL: a 2 to 4 word title that celebrates their year, taken from something they made, loved or said with joy. Never a put-down, and never a line where they made themselves small. Read it out loud: no double meanings --></h1>
  </div>
</header>

<dialog class="big" id="big">
  <button class="x" type="button" aria-label="Close">&times;</button>
  <img src="frame.jpg" onerror="this.onerror=null;this.src=window.YIF_EMPTY;this.closest('.hero,dialog')&&document.documentElement.classList.add('nopic')" alt="<!-- FILL: a few words describing the picture -->">
  <p class="q"><!-- FILL: "the quote that goes with the picture", in their exact words --></p>
  <p class="d"><!-- FILL: the date of that quote --></p>
</dialog>

<section class="intro" style="border-top:0">
  <div class="grid2">
    <p><!-- FILL: why the title (one or two sentences) --></p>
    <p>This was read in full: every message, one month at a time, then laid side by side. Nothing here is a guess. Every point has your words and a date.</p>
  </div>
</section>

<section>
  <div class="sec-head"><h2>What was read</h2><span class="lab">And what wasn't</span></div>
  <div class="grid2 read">
    <div><p><!-- FILL: sources, message counts, months covered --></p></div>
    <div><p><!-- FILL: what was out of reach, and a line that the page is private --></p></div>
  </div>
</section>

<section>
  <div class="sec-head"><h2>The year underneath</h2><span class="lab">What the work sat on top of</span></div>
  <div class="tl">
    <!-- FILL: 8 to 12 of these -->
    <div><b>Date</b><p>What happened, with <i>"their words"</i> where they have them.</p></div>
    <div><b>Date</b><p>What happened, with <i>"their words"</i> where they have them.</p></div>
    <div><b>Date</b><p>What happened, with <i>"their words"</i> where they have them.</p></div>
    <div><b>Date</b><p>What happened, with <i>"their words"</i> where they have them.</p></div>
  </div>
</section>

<section>
  <div class="sec-head"><h2>What you made</h2><span class="lab">The work, month by month</span></div>
  <p class="made-intro"><!-- FILL: two or three sentences on the year's body of work, in plain counts (films, apps, essays, people they built for). --> Everything they made this year in plain counts: the films, the apps, the essays, the people they built things for. Under each month is the line where they were happiest about it.</p>
  <div class="made">
    <!-- FILL: one block per month that had work in it, every project named, and the line where they were happiest about it -->
    <div><b>Month</b><ul><li><em>Thing they made</em>, what it was in a few words.</li><li><em>Thing they made</em>, who it was for.</li><li><em>Thing they made</em>, how it went.</li></ul><p class="joy"><span class="q">"Their happiest line about it"</span><span class="d">Day and month</span></p></div>
    <div><b>Month</b><ul><li><em>Thing they made</em>, what it was in a few words.</li><li><em>Thing they made</em>, who it was for.</li><li><em>Thing they made</em>, how it went.</li></ul><p class="joy"><span class="q">"Their happiest line about it"</span><span class="d">Day and month</span></p></div>
    <div><b>Month</b><ul><li><em>Thing they made</em>, what it was in a few words.</li><li><em>Thing they made</em>, who it was for.</li><li><em>Thing they made</em>, how it went.</li></ul><p class="joy"><span class="q">"Their happiest line about it"</span><span class="d">Day and month</span></p></div>
  </div>
</section>

<section>
  <div class="sec-head"><h2>The short version</h2><span class="lab">Then the receipts</span></div>
  <div class="short">
    <!-- FILL: one per pattern -->
    <div>The pattern in one sentence.<span>A short supporting line.</span></div>
    <div>The pattern in one sentence.<span>A short supporting line.</span></div>
    <div>The pattern in one sentence.<span>A short supporting line.</span></div>
  </div>
</section>

<!-- FILL: one <article> per pattern, 6 to 9, deepest last -->
<article class="pat">
  <span class="num">01</span>
  <h3>The pattern, in one sentence that could only be about them.</h3>
  <div class="body">
    <div class="see">
      <p>What it means, in plain words.</p>
      <p>Why it matters, or what it connects to.</p>
    </div>
    <ul class="rc">
      <li><b>Date</b><span class="rt"><i>"Their exact words"</i>, set against what they did.</span></li>
    </ul>
  </div>
</article>

<section>
  <div class="sec-head"><h2>What changed in you</h2><span class="lab">Inner shifts, dated</span></div>
  <div class="shift">
    <!-- FILL: 3 or 6 of these. If you have 4, change the class above to "shift c2" -->
    <div><h4>From this to that</h4><p>"Their words" (date) to "their words" (date).</p></div>
    <div><h4>From this to that</h4><p>"Their words" (date) to "their words" (date).</p></div>
    <div><h4>From this to that</h4><p>"Their words" (date) to "their words" (date).</p></div>
  </div>
</section>

<section>
  <div class="sec-head"><h2>Lines of the year</h2><span class="lab">Yours, verbatim</span></div>
  <div class="lines">
    <!-- FILL: 8 to 12, an even number -->
    <div>Their line.<span>Date</span></div>
    <div>Their line.<span>Date</span></div>
  </div>
</section>

<section class="closing">
  <div class="sec-head" style="margin-bottom:24px"><span class="lab">The year, in three sentences</span><span class="lab">The year</span></div>
  <p class="big">Three sentences, built only from what the patterns showed, about what this year was for them.<!-- FILL --></p>
  <div class="grid2">
    <div><p class="lab" style="margin-bottom:12px">If you carry one thing forward</p><p><!-- FILL: one thing, in their own terms --></p></div>
    <div><p class="lab" style="margin-bottom:12px">Practical things the reads caught</p><p class="small"><!-- FILL: keys or passwords pasted into chats, facts that don't match. Or remove this block. --></p></div>
  </div>
</section>

<footer><span class="lab">Private &middot; read on this computer only</span><span class="lab">Made with Year in Full, by <a href="https://melissaibeery.substack.com/" style="color:inherit">Melissa Beery</a></span></footer>

<script>
/* Typographic tidy: keep the first word of a sentence with the next word, and the last two words of a block together. */
(()=>{const sel='p,h1,h2,h3,h4,li,.short div,.lines div,.tl div';
document.querySelectorAll(sel).forEach(el=>{
  const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);const nodes=[];while(w.nextNode())nodes.push(w.currentNode);
  nodes.forEach(n=>{n.nodeValue=n.nodeValue.replace(/(\w)-(\w)/g,'$1‑$2').replace(/(\w)\/(\w)/g,'$1⁠/⁠$2').replace(/([.!?]["”’)]?\s+|^\s*)([^\s]+) (?=\S)/g,(m,a,b)=>a+b+' ')});
  for(let k=nodes.length-1;k>=0;k--){const v=nodes[k].nodeValue;if(/\S\s+\S+\s*$/.test(v)){nodes[k].nodeValue=v.replace(/\s+(\S+)\s*$/,' $1');break}if(v.trim())break}
});})();
</script>
<script>
/* The room: the stone colonnade over the moving cloud film, your picture set into the frame, and the title on the floor.
   The stone photograph is 3120 x 2419. Its arches and the frame's mat are see-through, so the film and the picture show
   behind it. If frame.jpg isn't there, the frame shows an empty mat that says where the picture goes. */
(()=>{const W0=3120,H0=2419,FLOOR=.5399,PIC=[[.66506,.40058],[.74263,.39272],[.73141,.55271],[.65321,.54651]],REFL=[[.6532,.628],[.7314,.634],[.7263,.79],[.66,.785]];
const hero=document.getElementById('hero'),st=document.getElementById('stage'),hit=document.getElementById('hit'),big=document.getElementById('big');
const pic=st.querySelector('.pic'),refl=st.querySelector('.refl'),stone=st.querySelector('.stone'),h=hero.querySelector('h1');
[pic,refl,big.querySelector('img')].forEach(i=>{if(i.complete&&!i.naturalWidth&&!/^data:/.test(i.src)){i.src=window.YIF_EMPTY;document.documentElement.classList.add('nopic')}});
stone.addEventListener('load',()=>hero.classList.add('lit'));if(stone.complete&&stone.naturalWidth)hero.classList.add('lit');
if(matchMedia('(prefers-reduced-motion: reduce)').matches)st.querySelectorAll('video').forEach(v=>{v.removeAttribute('autoplay');v.pause()});
function quad(w,h,q){const src=[[0,0],[w,0],[w,h],[0,h]],M=[],b=[];for(let i=0;i<4;i++){const[x,y]=src[i],[u,v]=q[i];M.push([x,y,1,0,0,0,-u*x,-u*y]);b.push(u);M.push([0,0,0,x,y,1,-v*x,-v*y]);b.push(v)}
for(let c=0;c<8;c++){let p=c;for(let r=c+1;r<8;r++)if(Math.abs(M[r][c])>Math.abs(M[p][c]))p=r;[M[c],M[p]]=[M[p],M[c]];[b[c],b[p]]=[b[p],b[c]];for(let r=0;r<8;r++)if(r!==c){const f=M[r][c]/M[c][c];for(let k=c;k<8;k++)M[r][k]-=f*M[c][k];b[r]-=f*b[c]}}
const g=b.map((v,i)=>v/M[i][i]);return`matrix3d(${g[0]},${g[3]},0,${g[6]},${g[1]},${g[4]},0,${g[7]},0,0,1,0,${g[2]},${g[5]},0,1)`}
function place(){const W=hero.clientWidth,H=hero.clientHeight,k=Math.max(W/W0,H/H0),sw=W0*k,sh=H0*k;
const cx=W/H<1?.66:.5,x=Math.min(0,Math.max(W-sw,W/2-cx*sw)),y=Math.min(0,Math.max(H-sh,.62*H-FLOOR*sh));
Object.assign(st.style,{width:sw+'px',height:sh+'px',left:x+'px',top:y+'px'});
const P=q=>q.map(([a,b])=>[a*sw,b*sh]),q=P(PIC),c=q.reduce((a,p)=>[a[0]+p[0]/4,a[1]+p[1]/4],[0,0]),gr=q.map(p=>[c[0]+(p[0]-c[0])*1.012,c[1]+(p[1]-c[1])*1.012]);
const bw=600,bh=800;pic.style.width=refl.style.width=bw+'px';pic.style.height=refl.style.height=bh+'px';
pic.style.transform=quad(bw,bh,gr);const r=P(REFL);refl.style.transform=quad(bw,bh,[r[3],r[2],r[1],r[0]]);
const xs=q.map(p=>p[0]+x),ys=q.map(p=>p[1]+y),pad=.28*(Math.max(...xs)-Math.min(...xs));
Object.assign(hit.style,{position:'absolute',zIndex:3,left:Math.min(...xs)-pad+'px',top:Math.min(...ys)-pad+'px',width:Math.max(...xs)-Math.min(...xs)+2*pad+'px',height:Math.max(...ys)-Math.min(...ys)+2*pad+'px'});
h.style.whiteSpace='nowrap';const w=h.parentElement.clientWidth;let s=Math.min(230,w*.22);h.style.fontSize=s+'px';while(h.scrollWidth>w&&s>34){s-=2;h.style.fontSize=s+'px'}if(h.scrollWidth>w)h.style.whiteSpace='normal'}
const tip=hero.querySelector('.toprow span+span'),noPic=()=>{if(document.documentElement.classList.contains('nopic'))tip.textContent='Private'};noPic();[pic,big.querySelector('img')].forEach(i=>i.addEventListener('error',()=>setTimeout(noPic)));
place();addEventListener('resize',place);document.fonts&&document.fonts.ready.then(place);
hit.addEventListener('click',()=>!document.documentElement.classList.contains('nopic')&&big.showModal?big.showModal():big.setAttribute('open',''));
big.addEventListener('click',e=>{if(e.target===big||e.target.closest('.x'))big.close()});})();
</script>
</body>
</html>
```
