#!/usr/bin/env python3
"""
Year in Full: pull your own words out of your AI history, one file per month.

Reads any mix of:
  - a Claude data export (the conversations-000.zip, or the conversations.json inside it)
  - a ChatGPT data export (the zip, or the conversations.json inside it)
  - your Claude Code history (pass --claude-code; reads ~/.claude/projects)

Writes raw/<source>-YYYY-MM.md (only the messages YOU typed, with time and chat name),
splitting any month too big to read in one go. Keeps earlier month notes only when that month's
words haven't changed (or none at all with --fresh). Copies the pictures the AI made in your
chats that year to pictures-found/ for the page's frames. Long pastes are trimmed.
Anything that looks like a key, token, password or card number is replaced first, in
chat names too. This is best effort: it can't catch every private detail. Counts the
year from every message you sent, before anything is trimmed. This script sends
nothing anywhere.

Usage:
  python3 extract.py --out ~/year-in-full-2026 --year 2026 path/to/export.zip [more exports...] [--claude-code]
"""
import argparse, collections, glob, hashlib, io, json, os, re, sys, zipfile
from datetime import datetime, timezone

VERSION = 2          # part of the run fingerprint, so notes from an older script aren't reused
KEY = re.compile(r'(sk-ant-[A-Za-z0-9_\-]{10,}|sk-proj-[A-Za-z0-9_\-]{10,}|sk-or-[A-Za-z0-9_\-]{20,}|sk-[A-Za-z0-9]{30,}|'
                 r'(?:sk|rk|pk)_(?:live|test)_[A-Za-z0-9]{10,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_\-]{30,}|xai-[A-Za-z0-9]{20,}|'
                 r'hf_[A-Za-z0-9]{30,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{20,}|xox[abeprs]-[A-Za-z0-9\-]{10,}|'
                 r'eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,})')
PEM = re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(?:-----END [A-Z ]*PRIVATE KEY-----|$)', re.S)
BEARER = re.compile(r'(?i)\b(bearer|token|authorization:?)\s+[A-Za-z0-9._~+/\-]{20,}=*')
URL_LOGIN = re.compile(r'(\b[a-z][a-z0-9+.\-]*://)[^/\s:@]+:[^/\s@]+@', re.I)
SECRET_ASSIGN = re.compile(r'(?i)\b(password|passwd|pwd|passcode|pass code|pin code|pin number|api[_ \-]?key|access[_ \-]?token|'
                           r'client[_ \-]?secret|secret[_ \-]?key|recovery codes?|backup codes?)(\s*(?:is|was|:|=|->)\s*)["\']?([^\s"\',;]{3,})'
                           r'|\b(secret|token|pin)(\s*[:=]\s*)["\']?([^\s"\',;]{3,})')
CARD = re.compile(r'\b(?:\d[ \-]?){12,18}\d\b')
SSN = re.compile(r'\b\d{3}-\d{2}-\d{4}\b')


def luhn(digits):
    s, alt = 0, False
    for d in reversed(digits):
        d = int(d)
        if alt:
            d = d * 2 - 9 if d > 4 else d * 2
        s, alt = s + d, not alt
    return s % 10 == 0


def scrub(t):
    """Best effort: replace keys, tokens, passwords, logins in links, card numbers and US social security numbers."""
    t = PEM.sub('[private key removed]', t)
    t = KEY.sub('[key removed]', t)
    t = BEARER.sub(lambda m: m.group(1) + ' [key removed]', t)
    t = URL_LOGIN.sub(lambda m: m.group(1) + '[login removed]@', t)
    t = SECRET_ASSIGN.sub(lambda m: (m.group(1) or m.group(4)) + (m.group(2) or m.group(5)) + '[removed]', t)
    t = CARD.sub(lambda m: '[card number removed]' if 13 <= len(re.sub(r'\D', '', m.group(0))) <= 19
                 and luhn(re.sub(r'\D', '', m.group(0))) else m.group(0), t)
    return SSN.sub('[number removed]', t)
SKIP_CC = re.compile(r'^\s*(<command-|<local-command|<system-reminder|Caveat:|\[Request interrupted|<bash-|'
                     r'<task-notification|<user-prompt-submit-hook)')
MAX_CHARS = 280_000   # one reader reads one file; bigger months get split


FENCE = re.compile(r'```[^\n]*\n(.*?)```', re.S)
PROSE = re.compile(r'[A-Za-z]{3,} [A-Za-z]{2,} [A-Za-z]{2,}')


def squeeze_data(t):
    """Collapse runs of 5+ lines that hold no sentences (logs, JSON, file lists) into one marker line."""
    out, run = [], []
    def flush():
        if len(run) >= 5:
            out.append(f'[{len(run)} lines of logs or data removed]')
        else:
            out.extend(run)
        run.clear()
    for line in t.split('\n'):
        if line.strip() and not PROSE.search(line) and (len(line.strip()) >= 25 or len(re.findall(r'[{}\[\]<>=/\\|;:_]', line)) >= 2):
            run.append(line)
        else:
            flush(); out.append(line)
    flush()
    return '\n'.join(out)


def squeezed(t):
    """Their words with machine output (system notes, long code blocks, logs) taken out, nothing trimmed yet."""
    t = re.sub(r'<system-reminder>.*?</system-reminder>', '', t, flags=re.S).strip()
    t = FENCE.sub(lambda m: m.group(0) if m.group(1).count('\n') <= 3 else f'[code block, {m.group(1).count(chr(10))} lines]', t)
    return squeeze_data(t)


def clean(t):
    t = squeezed(scrub(t))                      # scrub first, so a trim can never leave half a key behind
    if len(t) > 4000:
        t = t[:1500] + '\n[... long paste trimmed ...]\n' + t[-500:]
    return t


def load_json_from(path):
    """Return the parsed conversations.json from a zip, a folder or the file itself."""
    if os.path.isdir(path):
        path = os.path.join(path, 'conversations.json')
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            names = [n for n in z.namelist() if n.endswith('conversations.json')]
            if not names:
                sys.exit(f'No conversations.json inside {path}. For Claude, download the "conversations" file from the export list.')
            with z.open(names[0]) as f:
                return json.load(io.TextIOWrapper(f, encoding='utf-8'))
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def iso(ts):
    """A timestamp in this computer's local time, so dates and hours match the person's own day."""
    try:
        if isinstance(ts, (int, float)):
            return datetime.fromtimestamp(ts).strftime('%Y-%m-%dT%H:%M')
        if ts:
            return datetime.fromisoformat(str(ts).replace('Z', '+00:00')).astimezone().strftime('%Y-%m-%dT%H:%M')
    except (ValueError, OSError):
        pass
    return (ts or '')[:16]


def from_export(data):
    """Yield (timestamp, chat name, text, source, message id) from a Claude or ChatGPT export."""
    for c in data:
        if 'chat_messages' in c:                                   # Claude
            name = scrub((c.get('name') or 'untitled').strip())
            for m in c.get('chat_messages', []):
                if m.get('sender') != 'human':
                    continue
                t = (m.get('text') or '').strip() or '\n'.join(
                    p.get('text', '') for p in (m.get('content') or []) if isinstance(p, dict) and p.get('type') == 'text').strip()
                if t:
                    yield iso(m.get('created_at')), name, t, 'claude', m.get('uuid')
        elif 'mapping' in c:                                       # ChatGPT
            name = scrub((c.get('title') or 'untitled').strip())
            for node in (c.get('mapping') or {}).values():
                m = (node or {}).get('message') or {}
                if (m.get('author') or {}).get('role') != 'user':
                    continue
                parts = (m.get('content') or {}).get('parts') or []
                t = '\n'.join(p for p in parts if isinstance(p, str)).strip()
                if t:
                    yield iso(m.get('create_time') or c.get('create_time')), name, t, 'chatgpt', m.get('id') or node.get('id')


def from_claude_code():
    root = os.path.expanduser('~/.claude/projects')
    for f in glob.glob(root + '/*/*.jsonl'):
        proj = os.path.basename(os.path.dirname(f))
        with open(f, errors='ignore') as fh:
            for line in fh:
                if '"type":"user"' not in line and '"type": "user"' not in line:
                    continue
                try:
                    d = json.loads(line)
                except Exception:
                    continue
                if d.get('type') != 'user' or d.get('isMeta') or d.get('isSidechain'):
                    continue
                m = d.get('message') or {}
                if m.get('role') != 'user':
                    continue
                c = m.get('content')
                t = c if isinstance(c, str) else '\n'.join(
                    x.get('text', '') for x in (c or []) if isinstance(x, dict) and x.get('type') == 'text')
                t = (t or '').strip()
                if t and not SKIP_CC.match(t):
                    yield iso(d.get('timestamp')), proj, t, 'code', 'at ' + str(d.get('timestamp'))   # a resumed session copies the exact time


def write_month(out, source, month, rows):
    rows.sort()
    # Pasted the exact same long message again this month? Keep the first and note the days it came back.
    # Short messages are always kept, every time: a line repeated across the year can be the finding.
    norm = lambda t: hashlib.sha1(re.sub(r'\W+', ' ', t.lower()).strip().encode()).hexdigest()
    first, again, kept = {}, collections.defaultdict(list), []
    for ts, name, t in rows:
        k = norm(t) if len(t) > 300 else None
        if k and k in first:
            again[k].append(ts[8:10].lstrip('0'))
            continue
        if k:
            first[k] = len(kept)
        kept.append([ts, name, t])
    for k, days in again.items():
        kept[first[k]][2] += f"\n[sent again this month on day {', '.join(days)}]"
    # One heading per chat per day, then just the time on each message.
    blocks, last = [], None
    for ts, name, t in kept:
        head = (ts[:10], name)
        h = f'## {ts[:10]} · {name}\n' if head != last else ''
        last = head
        blocks.append(f'{h}[{ts[11:16]}] {t}\n\n')
    total = sum(len(b) for b in blocks)
    n = max(1, -(-total // MAX_CHARS))            # parts needed, then split evenly
    target = total / n
    parts, cur, cnt = [], '', 0
    for b in blocks:
        if cur and len(parts) < n - 1 and len(cur) + len(b) > target:
            parts.append((cur, cnt)); cur, cnt = '', 0
        cur += b; cnt += 1
    parts.append((cur, cnt))
    names = []
    for i, (body, cnt) in enumerate(parts):
        suffix = '' if len(parts) == 1 else f'-{i + 1:02d}'
        fn = f'{source}-{month}{suffix}.md'
        with open(os.path.join(out, 'raw', fn), 'w') as o:
            o.write(f'# Your messages in {source}, {month}{" (part " + str(i + 1) + ")" if len(parts) > 1 else ""}\n\n{body}')
        names.append((fn, len(body), cnt))
    return names


IMG = re.compile(r'\.(png|jpe?g|webp|gif|heic)$', re.I)


def chatgpt_picture_info(data):
    """In a ChatGPT export, find each picture's file id, its date, the chat, and the prompt typed just before it.
    A picture counts as made by the AI only when an image tool returned it with generation details.
    Anything else (photos they uploaded, files from elsewhere) is marked 'other' and never copied."""
    info = {}
    for c in data:
        if 'mapping' not in c:
            continue
        chat = scrub((c.get('title') or 'untitled').strip())
        msgs = [(n or {}).get('message') or {} for n in (c.get('mapping') or {}).values()]
        msgs = sorted((m for m in msgs if m), key=lambda m: m.get('create_time') or 0)
        last_prompt = ''
        for m in msgs:
            role = (m.get('author') or {}).get('role')
            parts = (m.get('content') or {}).get('parts') or []
            text = ' '.join(p for p in parts if isinstance(p, str)).strip()
            if role == 'user' and text:
                last_prompt = text
            for p in parts:
                if isinstance(p, dict) and str(p.get('asset_pointer', '')).count('://'):
                    fid = p['asset_pointer'].split('://', 1)[1]
                    md = p.get('metadata') or {}
                    gen = md.get('dalle') if isinstance(md.get('dalle'), dict) else md.get('generation')
                    made = role == 'tool' and isinstance(gen, dict)
                    gen = gen if made else {}
                    prompt = (gen.get('prompt') if made else '') or (last_prompt if made else '')
                    info[fid] = {'date': iso(m.get('create_time') or c.get('create_time'))[:10], 'chat': chat,
                                 'prompt': scrub(prompt)[:300], 'kind': 'made' if made else 'other', 'from': 'ChatGPT export'}
    return info


def copy_pictures(paths, dest, info, year):
    """Copy the pictures the AI made in chat that year into dest, with their date, chat and prompt in catalog.json.
    Uploaded photos, and anything the export can't show was made by the AI, are never copied."""
    os.makedirs(dest, exist_ok=True)
    cat_path = os.path.join(dest, 'catalog.json')
    cat = json.load(open(cat_path)) if os.path.exists(cat_path) else {}
    n = 0
    for p in paths:
        p = os.path.expanduser(p)
        if not zipfile.is_zipfile(p):
            continue
        with zipfile.ZipFile(p) as z:
            for name in z.namelist():
                if not IMG.search(name) or name.startswith('__MACOSX') or z.getinfo(name).file_size < 20_000:
                    continue
                base = os.path.basename(name)
                meta = next((v for k, v in info.items() if base.startswith(k)), None)
                if not meta or meta.get('kind') != 'made' or not meta.get('date', '').startswith(year):
                    continue                            # only pictures the AI made in chat that year, never uploads
                with z.open(name) as src, open(os.path.join(dest, base), 'wb') as dst:
                    dst.write(src.read())
                n += 1
                cat[base] = meta
    with open(cat_path, 'w') as f:
        json.dump(cat, f, indent=1)
    return n


def keep_or_set_aside(out, fresh):
    """A month's notes are kept only when that month's words are exactly the same as when it was read, so a review
    is never stitched together from two different exports (or from Claude Code history that has grown since).
    Notes that don't match, or every note with --fresh, are moved into older-run-<time>/notes, never deleted."""
    raw_dir, notes_dir, run_path = os.path.join(out, 'raw'), os.path.join(out, 'notes'), os.path.join(out, 'run.json')
    now = {f[:-3]: hashlib.sha256(f'v{VERSION}|'.encode() + open(os.path.join(raw_dir, f), 'rb').read()).hexdigest()[:16]
           for f in os.listdir(raw_dir) if f.endswith('.md')}
    before = (json.load(open(run_path)).get('months') or {}) if os.path.exists(run_path) else {}
    kept, moved, aside = [], [], os.path.join(out, 'older-run-' + datetime.now().strftime('%Y%m%d-%H%M%S'), 'notes')
    for n in sorted(os.listdir(notes_dir)):
        stems = n[:-3].split('+') if n.endswith('.md') else [None]   # a paired read is named file1+file2.md
        if not fresh and all(st in now and before.get(st) == now[st] for st in stems):
            kept.append(n)
            continue
        os.makedirs(aside, exist_ok=True)
        os.rename(os.path.join(notes_dir, n), os.path.join(aside, n))
        moved.append(n)
    with open(run_path, 'w') as f:
        json.dump({'months': now, 'made': datetime.now().isoformat(timespec='seconds')}, f, indent=1)
    if kept:
        print(f'Kept {len(kept)} month notes from the last run: their words are unchanged.')
    if moved:
        print(f'Moved {len(moved)} older month notes to {os.path.dirname(aside)}, so those months are read fresh.')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('exports', nargs='*', help='Claude or ChatGPT export zips, folders or conversations.json files')
    ap.add_argument('--out', required=True, help='working folder for this review')
    ap.add_argument('--year', default=str(datetime.now().year))
    ap.add_argument('--claude-code', action='store_true', help='also read your Claude Code history')
    ap.add_argument('--fresh', action='store_true', help='start fresh: move every earlier month note aside')
    ap.add_argument('--no-pictures', action='store_true', help="don't copy any pictures out of the export")
    a = ap.parse_args()
    os.umask(0o077)                                 # everything written here is readable by this user only
    out = os.path.expanduser(a.out)
    os.makedirs(out, exist_ok=True)
    os.chmod(out, 0o700)                            # and so is the working folder, on a shared computer too
    seen, by, every = set(), collections.defaultdict(list), []
    loaded = [load_json_from(os.path.expanduser(p)) for p in a.exports]
    sources = [from_export(d) for d in loaded]
    pic_info = {}
    for d in loaded:
        pic_info.update(chatgpt_picture_info(d))
    if a.claude_code:
        sources.append(from_claude_code())
    for gen in sources:
        for ts, name, t, src, mid in gen:
            if not ts.startswith(a.year):
                continue
            # The same record twice (the same export added twice, or a resumed Claude Code session copying its
            # history into a new file) has the same message id. Real repeats, even in the same minute, are kept.
            h = hashlib.md5('\x1f'.join((src, str(mid), t) if mid else (src, ts, name, t)).encode()).hexdigest()
            if h in seen:
                continue
            seen.add(h)
            every.append((ts, name, t))
            c = clean(t)
            if len(c) >= 2:
                by[(src, ts[:7])].append((ts, name, c))

    if not by:
        sys.exit(f'Found no messages from {a.year}. Check the export paths and the --year.')
    raw_dir, notes_dir = os.path.join(out, 'raw'), os.path.join(out, 'notes')
    if os.path.isdir(raw_dir):                      # raw/ is rebuilt from the export every time
        for f in os.listdir(raw_dir):
            os.remove(os.path.join(raw_dir, f))
    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(notes_dir, exist_ok=True)
    total = 0
    print(f'Wrote to {out}/raw:')
    for (src, month), rows in sorted(by.items()):
        for fn, size, cnt in write_month(out, src, month, rows):
            print(f'  {fn:28} {cnt:6} messages  {size // 1000:5}k chars')
        total += len(rows)
    print(f'{len(every)} of your messages from {a.year}.')
    keep_or_set_aside(out, a.fresh)
    # The year in numbers, counted here so the page's numbers are exact (an AI counting by eye drifts).
    # Counted from every message they sent, before anything was trimmed. Words leave out logs and long code.
    all_rows = every
    days = sorted({datetime.strptime(ts[:10], '%Y-%m-%d').date() for ts, _, _ in all_rows})
    best = run = 1
    for d0, d1 in zip(days, days[1:]):
        run = run + 1 if (d1 - d0).days == 1 else 1
        best = max(best, run)
    per_month = collections.Counter(ts[:7] for ts, _, _ in all_rows)
    top = per_month.most_common(1)[0]
    stats = {'messages': len(all_rows), 'words_typed': sum(len(squeezed(t).split()) for _, _, t in all_rows),
             'days_active': len(days), 'longest_streak_days': best if days else 0,
             'chats': len({n for _, n, _ in all_rows}),
             'busiest_month': datetime.strptime(top[0], '%Y-%m').strftime('%B'), 'busiest_month_messages': top[1],
             'busiest_month_key': top[0],
             'peak_hour_by_month': {m: collections.Counter(int(ts[11:13]) for ts, _, _ in all_rows if ts[:7] == m).most_common(1)[0][0]
                                    for m in sorted(per_month)}}
    with open(os.path.join(out, 'stats.json'), 'w') as f:
        json.dump(stats, f, indent=1)
    print(f"The year in numbers (stats.json): {stats['words_typed']:,} words typed, {stats['days_active']} days active, "
          f"longest run {stats['longest_streak_days']} days, busiest month {stats['busiest_month']}.")
    chars = sum(os.path.getsize(os.path.join(out, 'raw', f)) for f in os.listdir(os.path.join(out, 'raw')))
    files = len(os.listdir(os.path.join(out, 'raw')))
    est = round((chars / 4 + files * 12_000) * 1.25 / 100_000) / 10
    print(f'Reading it all will take roughly {est} million tokens across {files} reads, plus the final comparison.')
    n = 0 if a.no_pictures else copy_pictures(a.exports, os.path.join(out, 'pictures-found'), pic_info, a.year)
    print(f'{n} pictures the AI made in your chats in {a.year}, copied to {out}/pictures-found.' if n else f'No AI-made pictures from {a.year} inside the export.')
    print(f'Everything is in {out}: raw/ and notes/ hold your private messages. To delete it, move that folder to the Trash.')


if __name__ == '__main__':
    main()
