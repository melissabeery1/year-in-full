#!/usr/bin/env python3
"""
Year in Full: check a finished page before it's opened.

  python3 check_page.py <working folder>/year-in-full.html

Quotes from someone's messages must go on the page as plain text. This compares the finished page with the
template it came from and fails if anything was added that could run or reach out: an extra script, an event
handler, a frame, a form, a redirect, a javascript: link, an outside link or picture, or a changed
Content-Security-Policy. Exit code 0 means the page passed. Nothing is sent anywhere.
"""
import os, re, sys

TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'page-template.html')
CSP = re.compile(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)">', re.I)
NEWSLETTER = 'https://melissaibeery.substack.com/'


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
