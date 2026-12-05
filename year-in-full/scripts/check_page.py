#!/usr/bin/env python3
"""
Year in Full: check a finished page before it's opened.

  python3 check_page.py <working folder>/year-in-full.html

Quotes from someone's messages must go on the page as plain text. This compares the finished page with the
template it came from and fails if anything was added or changed that could run or reach out: a script whose
code differs from the template's by even one character, a year-in-numbers block that isn't plain numbers, an
event handler the template doesn't have, a frame, a form, a redirect, a javascript: link, an outside link or
picture, or a changed Content-Security-Policy. Exit code 0 means the page passed. Nothing is sent anywhere.
"""
import json, os, re, sys

TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'page-template.html')
CSP = re.compile(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)">', re.I)
NEWSLETTER = 'https://melissaibeery.substack.com/'
SCRIPT = re.compile(r'<script\b([^>]*)>(.*?)</script>', re.S | re.I)
HANDLER = re.compile(r'\son[a-z]+\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))', re.I)
MONTH = re.compile(r'^\d{4}-\d{2}$')


def code_scripts(html):
    return [(' '.join(a.split()), c.strip()) for a, c in SCRIPT.findall(html) if 'application/json' not in a.lower()]


def year_block_ok(html):
    """The one block the run fills: {"busiest": "YYYY-MM", "hours": {"YYYY-MM": 0-23, ...}} and nothing else."""
    blocks = [c for a, c in SCRIPT.findall(html) if 'application/json' in a.lower()]
    if len(blocks) != 1:
        return False
    text = re.sub(r'<!--.*?-->', '', blocks[0], flags=re.S).strip()
    if not text:
        return True
    try:
        d = json.loads(text)
    except ValueError:
        return False
    if not isinstance(d, dict):
        return False
    hours = d.get('hours', {})
    return (set(d) <= {'busiest', 'hours'}
            and (d.get('busiest') is None or (isinstance(d['busiest'], str) and MONTH.match(d['busiest'])))
            and isinstance(hours, dict)
            and all(MONTH.match(k) and isinstance(v, int) and 0 <= v <= 23 for k, v in hours.items()))


def counts(html):
    html = re.sub(r'<!--.*?-->', '', html, flags=re.S)
    return {
        'scripts': len(re.findall(r'<script\b', html, re.I)),
        'event handlers': len(re.findall(r'\son[a-z]+\s*=', html, re.I)),
        'frames, forms or embeds': len(re.findall(r'<(iframe|frame|object|embed|form|base|link)\b', html, re.I)),
        'redirects': len(re.findall(r'http-equiv\s*=\s*["\']?refresh', html, re.I)),
        'javascript: links': len(re.findall(r'javascript:', html, re.I)),
        'outside links or pictures': len([u for u in re.findall(r'(?:src|href|action|poster|srcset)\s*=\s*["\']?\s*(https?:[^"\'\s>]*)', html, re.I)
                                          if u != NEWSLETTER]),
    }


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    page, template = open(sys.argv[1], encoding='utf-8').read(), open(TEMPLATE, encoding='utf-8').read()
    problems = []
    want, got = CSP.search(template), CSP.search(page)
    if not got or got.group(1) != want.group(1):
        problems.append('the Content-Security-Policy line is missing or changed: copy it back from the template')
    if code_scripts(page) != code_scripts(template):
        problems.append("a script differs from the template's: copy every script back from the template exactly")
    if not year_block_ok(page):
        problems.append('the year-in-numbers block holds something other than {"busiest": "YYYY-MM", "hours": {"YYYY-MM": hour}}')
    allowed = {next(g for g in m if g) for m in HANDLER.findall(template)}
    if any(next((g for g in m if g), '') not in allowed for m in HANDLER.findall(re.sub(r'<!--.*?-->', '', page, flags=re.S))):
        problems.append("an event handler the template doesn't have")
    base, now = counts(template), counts(page)
    for k in base:
        if now[k] > base[k]:
            problems.append(f'{now[k] - base[k]} extra {k}: a quote probably went in as markup. Write & < > " as &amp; &lt; &gt; &quot;')
    if problems:
        print('FAIL ' + sys.argv[1])
        for p in problems:
            print('  - ' + p)
        sys.exit(1)
    print('PASS: the page adds nothing that can run or reach the internet.')


if __name__ == '__main__':
    main()
