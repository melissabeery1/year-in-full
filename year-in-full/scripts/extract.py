#!/usr/bin/env python3
"""
Year in Full: pull your own words out of your AI history, one file per month.

Reads any mix of:
  - a Claude data export (the conversations-000.zip, or the conversations.json inside it)
  - a ChatGPT data export (the zip, or the conversations.json inside it)
  - your Claude Code history (pass --claude-code; reads ~/.claude/projects)

Writes raw/<source>-YYYY-MM.md (only the messages YOU typed, with time and chat name),
splitting any month too big to read in one go. Long pastes are trimmed. Anything that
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


def clean(t):
    t = re.sub(r'<system-reminder>.*?</system-reminder>', '', t, flags=re.S).strip()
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
    if isinstance(ts, (int, float)):
        return datetime.fromtimestamp(ts, tz=timezone.utc).strftime('%Y-%m-%dT%H:%M')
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
    blocks = [f'## {ts} · {name}\n{t}\n\n' for ts, name, t in rows]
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
    sources = [from_export(load_json_from(os.path.expanduser(p))) for p in a.exports]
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


if __name__ == '__main__':
    main()
