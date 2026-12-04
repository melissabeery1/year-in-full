#!/usr/bin/env python3
"""
Year in Full: pull your own words out of your AI history, one file per month.

Reads any mix of:
  - a Claude data export (the conversations-000.zip, or the conversations.json inside it)
  - a ChatGPT data export (the zip, or the conversations.json inside it)
  - your Claude Code history (pass --claude-code; reads ~/.claude/projects)

Writes raw/<source>-YYYY-MM.md (only the messages YOU typed, with time and chat name),
splitting any month too big to read in one go. Copies any pictures in the export to
pictures-found/ for the page's frames. Long pastes are trimmed. Anything that
looks like an API key is replaced with [key removed]. Nothing leaves your computer.

Usage:
  python3 extract.py --out ~/year-in-full-2026 --year 2026 path/to/export.zip [more exports...] [--claude-code]
"""
import argparse, collections, glob, hashlib, io, json, os, re, sys, zipfile
from datetime import datetime, timezone

KEY = re.compile(r'(sk-ant-[A-Za-z0-9_\-]{10,}|sk-proj-[A-Za-z0-9_\-]{10,}|sk-[A-Za-z0-9]{30,}|'
                 r'AIza[0-9A-Za-z_\-]{30,}|xai-[A-Za-z0-9]{20,}|hf_[A-Za-z0-9]{30,}|gh[pousr]_[A-Za-z0-9]{30,})')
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


def clean(t):
    t = re.sub(r'<system-reminder>.*?</system-reminder>', '', t, flags=re.S).strip()
    t = FENCE.sub(lambda m: m.group(0) if m.group(1).count('\n') <= 3 else f'[code block, {m.group(1).count(chr(10))} lines]', t)
    t = squeeze_data(t)
    if len(t) > 4000:
        t = t[:1500] + '\n[... long paste trimmed ...]\n' + t[-500:]
    return KEY.sub('[key removed]', t)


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
    """Yield (timestamp, chat name, text, source) from a Claude or ChatGPT export."""
    for c in data:
        if 'chat_messages' in c:                                   # Claude
            name = (c.get('name') or 'untitled').strip()
            for m in c.get('chat_messages', []):
                if m.get('sender') != 'human':
                    continue
                t = (m.get('text') or '').strip() or '\n'.join(
                    p.get('text', '') for p in (m.get('content') or []) if isinstance(p, dict) and p.get('type') == 'text').strip()
                if t:
                    yield iso(m.get('created_at')), name, t, 'claude'
        elif 'mapping' in c:                                       # ChatGPT
            name = (c.get('title') or 'untitled').strip()
            for node in (c.get('mapping') or {}).values():
                m = (node or {}).get('message') or {}
                if (m.get('author') or {}).get('role') != 'user':
                    continue
                parts = (m.get('content') or {}).get('parts') or []
                t = '\n'.join(p for p in parts if isinstance(p, str)).strip()
                if t:
                    yield iso(m.get('create_time') or c.get('create_time')), name, t, 'chatgpt'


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
                    yield iso(d.get('timestamp')), proj, t, 'code'


def write_month(out, source, month, rows):
    rows.sort()
    # Pasted the same long message again this month? Keep the first, note the repeats.
    norm = lambda t: re.sub(r'\W+', ' ', t.lower()).strip()[:300]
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
        suffix = '' if len(parts) == 1 else '-' + 'abcdefghij'[i]
        fn = f'{source}-{month}{suffix}.md'
        with open(os.path.join(out, 'raw', fn), 'w') as o:
            o.write(f'# Your messages in {source}, {month}{" (part " + str(i + 1) + ")" if len(parts) > 1 else ""}\n\n{body}')
        names.append((fn, len(body), cnt))
    return names


IMG = re.compile(r'\.(png|jpe?g|webp|gif|heic)$', re.I)


def chatgpt_picture_info(data):
    """In a ChatGPT export, find each picture's file id, its date, the chat, and the prompt typed just before it."""
    info = {}
    for c in data:
        if 'mapping' not in c:
            continue
        chat = (c.get('title') or 'untitled').strip()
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
                    info[fid] = {'date': iso(m.get('create_time') or c.get('create_time'))[:10], 'chat': chat,
                                 'prompt': KEY.sub('[key removed]', (text if role == 'user' else last_prompt)[:300]),
                                 'kind': 'uploaded' if role == 'user' else 'made', 'from': 'ChatGPT export'}
    return info


def copy_pictures(paths, dest, info):
    """Copy the pictures the AI made in chat into dest, with their date, chat and prompt in catalog.json. Uploaded photos are skipped."""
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
                with z.open(name) as src, open(os.path.join(dest, base), 'wb') as dst:
                    dst.write(src.read())
                n += 1
                meta = next((v for k, v in info.items() if base.startswith(k)), None)
                if not meta or meta.get('kind') != 'made':
                    os.remove(os.path.join(dest, base))   # only pictures the AI made in chat, never photos they uploaded
                    n -= 1
                    continue
                cat[base] = meta
    with open(cat_path, 'w') as f:
        json.dump(cat, f, indent=1)
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('exports', nargs='*', help='Claude or ChatGPT export zips, folders or conversations.json files')
    ap.add_argument('--out', required=True, help='working folder for this review')
    ap.add_argument('--year', default=str(datetime.now().year))
    ap.add_argument('--claude-code', action='store_true', help='also read your Claude Code history')
    a = ap.parse_args()
    out = os.path.expanduser(a.out)
    os.makedirs(os.path.join(out, 'raw'), exist_ok=True)
    os.makedirs(os.path.join(out, 'notes'), exist_ok=True)

    seen, by = set(), collections.defaultdict(list)
    loaded = [load_json_from(os.path.expanduser(p)) for p in a.exports]
    sources = [from_export(d) for d in loaded]
    pic_info = {}
    for d in loaded:
        pic_info.update(chatgpt_picture_info(d))
    if a.claude_code:
        sources.append(from_claude_code())
    for gen in sources:
        for ts, name, t, src in gen:
            if not ts.startswith(a.year):
                continue
            t = clean(t)
            h = hashlib.md5((src + t).encode()).hexdigest()
            if len(t) < 2 or h in seen:
                continue
            seen.add(h)
            by[(src, ts[:7])].append((ts, name, t))

    if not by:
        sys.exit(f'Found no messages from {a.year}. Check the export paths and the --year.')
    total = 0
    print(f'Wrote to {out}/raw:')
    for (src, month), rows in sorted(by.items()):
        for fn, size, cnt in write_month(out, src, month, rows):
            print(f'  {fn:28} {cnt:6} messages  {size // 1000:5}k chars')
        total += len(rows)
    print(f'{total} of your messages from {a.year}.')
    # The year in numbers, counted here so the page's numbers are exact (an AI counting by eye drifts).
    all_rows = [r for rows in by.values() for r in rows]
    days = sorted({datetime.strptime(ts[:10], '%Y-%m-%d').date() for ts, _, _ in all_rows})
    best = run = 1
    for d0, d1 in zip(days, days[1:]):
        run = run + 1 if (d1 - d0).days == 1 else 1
        best = max(best, run)
    per_month = collections.Counter(ts[:7] for ts, _, _ in all_rows)
    top = per_month.most_common(1)[0]
    stats = {'messages': len(all_rows), 'words_typed': sum(len(t.split()) for _, _, t in all_rows),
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
    n = copy_pictures(a.exports, os.path.join(out, 'pictures-found'), pic_info)
    print(f'{n} pictures the AI made in your chats, copied to {out}/pictures-found.' if n else 'No AI-made pictures inside the export.')


if __name__ == '__main__':
    main()
