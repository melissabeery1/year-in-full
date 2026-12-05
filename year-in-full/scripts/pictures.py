#!/usr/bin/env python3
"""
Year in Full: keep a catalog of the pictures someone already has, so each frame on the page
gets a picture chosen on purpose (by date and by what it shows), not just the newest ones.

  python3 pictures.py add <folder> <file> [--date YYYY-MM-DD] [--prompt "what they typed"] [--source Runway]
      Record a picture you downloaded from an image account, with its date and prompt.
  python3 pictures.py build <folder>
      Date every picture in the folder (from the catalog, the picture's own date, or the file)
      and write catalog.md grouped by month.
  python3 pictures.py reset <folder>
      Start a run with no pictures: move this folder, the page's pictures folder and frame.jpg
      from any earlier run into older-run-<time>, so nothing gathered before is reused.

Only works on a folder called pictures-found inside a year-in-full-<year> working folder,
so it can never be pointed at Downloads, Desktop or a photo library. Nothing is sent anywhere.
"""
import argparse, importlib.util, json, os, re, shutil, struct, subprocess, sys
from collections import defaultdict
from datetime import datetime

IMG = re.compile(r'\.(png|jpe?g|webp|gif|heic)$', re.I)
_spec = importlib.util.spec_from_file_location('yif_extract', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'extract.py'))
_extract = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_extract)
scrub = _extract.scrub                     # the same key, password and card scrub the messages get


def load(folder):
    p = os.path.join(folder, 'catalog.json')
    return json.load(open(p)) if os.path.exists(p) else {}


def save(folder, cat):
    with open(os.path.join(folder, 'catalog.json'), 'w') as f:
        json.dump(cat, f, indent=1)


def exif_date(path):
    """DateTimeOriginal (or DateTime) from a JPEG's EXIF block, as YYYY-MM-DD. Standard library only."""
    try:
        with open(path, 'rb') as f:
            d = f.read(256_000)
        if d[:2] != b'\xff\xd8':
            return None
        i = 2
        while i < len(d) - 4:
            if d[i] != 0xFF:
                return None
            marker, size = d[i + 1], struct.unpack('>H', d[i + 2:i + 4])[0]
            if marker == 0xE1 and d[i + 4:i + 10] == b'Exif\x00\x00':
                t = d[i + 10:i + 2 + size]
                e = '<' if t[:2] == b'II' else '>'
                def ifd(off):
                    n = struct.unpack(e + 'H', t[off:off + 2])[0]
                    out = {}
                    for k in range(n):
                        b = off + 2 + 12 * k
                        tag, typ, cnt, val = struct.unpack(e + 'HHII', t[b:b + 12])
                        out[tag] = (typ, cnt, val, b + 8)
                    return out
                def text(entry):
                    typ, cnt, val, at = entry
                    raw = t[val:val + cnt] if cnt > 4 else t[at:at + cnt]
                    return raw.split(b'\x00')[0].decode('ascii', 'ignore')
                ifd0 = ifd(struct.unpack(e + 'I', t[4:8])[0])
                if 0x8769 in ifd0:
                    sub = ifd(ifd0[0x8769][2])
                    if 0x9003 in sub:
                        return text(sub[0x9003])[:10].replace(':', '-')
                if 0x0132 in ifd0:
                    return text(ifd0[0x0132])[:10].replace(':', '-')
                return None
            i += 2 + size
    except Exception:
        return None
    return None


def mac_date(path):
    try:
        out = subprocess.run(['mdls', '-raw', '-name', 'kMDItemContentCreationDate', path],
                             capture_output=True, text=True, timeout=10).stdout.strip()
        return out[:10] if re.match(r'\d{4}-\d\d-\d\d', out) else None
    except Exception:
        return None


def check_folder(folder):
    """Refuse anything but <somewhere>/year-in-full-<year>/pictures-found."""
    folder = os.path.realpath(folder)
    if os.path.basename(folder) != 'pictures-found' or not os.path.basename(os.path.dirname(folder)).startswith('year-in-full'):
        sys.exit(f'pictures.py only works on a pictures-found folder inside a year-in-full working folder, not {folder}.')
    return folder


def reset(folder):
    """Move anything a previous run gathered or chose out of the way, so this run starts with no pictures."""
    work = os.path.dirname(folder)
    old = [p for p in (folder, os.path.join(work, 'pictures'), os.path.join(work, 'frame.jpg')) if os.path.exists(p)]
    if old:
        aside = os.path.join(work, 'older-run-' + datetime.now().strftime('%Y%m%d-%H%M%S'))
        os.makedirs(aside, exist_ok=True)
        for p in old:
            shutil.move(p, os.path.join(aside, os.path.basename(p)))
        print(f'Moved pictures from an earlier run to {aside}. This run starts with none.')
    os.makedirs(folder, exist_ok=True)


def build(folder):
    cat = load(folder)
    for f in sorted(os.listdir(folder)):
        p = os.path.join(folder, f)
        if not IMG.search(f) or os.path.getsize(p) < 20_000:
            continue
        if f.lower().endswith('.heic'):                     # Chrome can't show .heic, so add a .jpg copy (Mac only)
            j = os.path.splitext(f)[0] + '.jpg'
            meta = cat.pop(f, {})
            if not os.path.exists(os.path.join(folder, j)) and subprocess.run(
                    ['sips', '-s', 'format', 'jpeg', p, '--out', os.path.join(folder, j)], capture_output=True).returncode != 0:
                continue
            cat[j] = {**meta, **cat.get(j, {}), 'date': cat.get(j, {}).get('date') or meta.get('date') or mac_date(p)}
            f, p = j, os.path.join(folder, j)              # the original .heic stays where it is
        e = cat.setdefault(f, {})
        if not e.get('date'):
            d = exif_date(p) or mac_date(p)
            if d:
                e['date'] = d
            else:
                e['date'], e['date_is_guess'] = datetime.fromtimestamp(os.path.getmtime(p)).strftime('%Y-%m-%d'), True
    cat = {k: v for k, v in cat.items() if os.path.exists(os.path.join(folder, k)) and not k.lower().endswith('.heic')}
    save(folder, cat)

    by = defaultdict(list)
    for f, e in cat.items():
        by[e.get('date', '')[:7]].append((e.get('date', ''), f, e))
    lines = ['# Pictures they already have', '',
             'One line per picture: date, file, where it came from, and the prompt they typed to make it.',
             'Choose each frame from here by date and meaning before looking at any image.', '']
    for month in sorted(by):
        label = datetime.strptime(month, '%Y-%m').strftime('%B %Y') if month else 'No date'
        lines.append(f'## {label} ({len(by[month])})')
        for d, f, e in sorted(by[month]):
            bits = [d + (' (file date, a guess)' if e.get('date_is_guess') else ''), f,
                    ' '.join(x for x in [e.get('kind', ''), 'in ' + e['from'] if e.get('from') else ''] if x)]
            if e.get('chat'):
                bits.append(f"chat: {scrub(e['chat'])}")
            if e.get('prompt'):
                bits.append(f"prompt: \"{scrub(e['prompt'])[:200]}\"")
            lines.append('- ' + ' · '.join(b for b in bits if b))
        lines.append('')
    with open(os.path.join(folder, 'catalog.md'), 'w') as f:
        f.write('\n'.join(lines))
    print(f'{len(cat)} pictures catalogued in {folder}/catalog.md:')
    for month in sorted(by):
        print(f'  {month or "no date":8} {len(by[month])}')


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest='cmd', required=True)
    a = sp.add_parser('add')
    a.add_argument('folder'); a.add_argument('file')
    a.add_argument('--date'); a.add_argument('--prompt'); a.add_argument('--source')
    b = sp.add_parser('build')
    b.add_argument('folder')
    r = sp.add_parser('reset')
    r.add_argument('folder')
    x = ap.parse_args()
    os.umask(0o077)                                 # pictures and catalogs are readable by this user only
    folder = check_folder(os.path.expanduser(x.folder))
    os.makedirs(os.path.dirname(folder), exist_ok=True)
    os.chmod(os.path.dirname(folder), 0o700)
    if x.cmd == 'reset':
        return reset(folder)
    os.makedirs(folder, exist_ok=True)
    if x.cmd == 'add':
        cat = load(folder)
        e = cat.setdefault(os.path.basename(x.file), {})
        if x.date: e['date'] = x.date[:10]
        if x.prompt: e['prompt'] = scrub(x.prompt)[:300]
        if x.source: e['from'] = x.source
        e.setdefault('kind', 'made')
        save(folder, cat)
    else:
        build(folder)


if __name__ == '__main__':
    main()
