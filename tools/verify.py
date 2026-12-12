#!/usr/bin/env python3
"""Check the built site before it goes live. Exits non-zero if anything is wrong.

    python3 tools/verify.py                 # checks _site/
    python3 tools/verify.py --shots         # also saves screenshots to _shots/ (phone, tablet, desktop)

Static checks: no leftover /_blob/ or .dc.html links, every internal link and image path exists.
Browser checks (needs Playwright) at 390, 820, 1440 and 1920px wide: page renders (dc-ready),
no JavaScript errors, no failed requests to the site itself, no broken images, no sideways scrolling."""
import argparse, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from _server import serve  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('site', nargs='?', default=os.path.join(ROOT, '_site'))
ap.add_argument('--shots', action='store_true')
args = ap.parse_args()
site = os.path.abspath(args.site)
files = set(os.listdir(site))
assets = set(os.listdir(os.path.join(site, 'assets')))
pages = sorted(f for f in files if f.endswith('.html'))
problems, external, used = [], set(), set()
for f in pages:
    s = open(os.path.join(site, f), encoding='utf-8').read()
    if '/_blob/' in s:
        problems.append('%s: leftover /_blob/ address' % f)
    if '.dc.html' in s:
        problems.append('%s: leftover .dc.html link' % f)
    for h in re.findall(r'(?:href|src)="([^"]+)"', s) + re.findall(r'"([A-Za-z0-9_-]+\.html)"', s):
        if h.startswith(('http://', 'https://')):
            external.add(h)
            continue
        if h.startswith(('mailto:', 'tel:', 'data:', '#', '/')) or '{{' in h:
            continue
        p = h.split('#')[0].split('?')[0]
        if p.startswith('assets/'):
            used.add(p[7:])
            if p[7:] not in assets:
                problems.append('%s: missing image %s' % (f, p))
        elif p in ('./', '.'):
            continue
        elif p and p not in files and p + '.html' not in files:
            problems.append('%s: link to missing page %s' % (f, p))
unused = sorted(assets - used)

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None
    print('WARNING: Playwright not installed; browser checks skipped.')

if sync_playwright:
    httpd, base = serve(site)
    if args.shots:
        os.makedirs(os.path.join(ROOT, '_shots'), exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for W in (390, 820, 1440, 1920):
            pg = b.new_page(viewport={'width': W, 'height': 900})
            errs, bad = [], []
            pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            pg.on('console', lambda c: c.type == 'error' and base in (c.location or {}).get('url', base)
                  and 'net::ERR' not in c.text and errs.append(c.text[:200]))
            pg.on('response', lambda r: r.status >= 400 and r.url.startswith(base) and bad.append('%d %s' % (r.status, r.url)))
            for f in pages:
                if f == '404.html':
                    continue
                errs.clear(); bad.clear()
                pg.goto(base + f, wait_until='load')
                try:
                    pg.wait_for_function("document.documentElement.classList.contains('dc-ready')", timeout=8000)
                except Exception:
                    problems.append('%dpx %s: page did not finish rendering' % (W, f))
                pg.wait_for_timeout(100)
                d = pg.evaluate("""() => ({
                    broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.getAttribute('src')),
                    sideways: document.documentElement.scrollWidth > document.documentElement.clientWidth + 1 })""")
                for e in errs:
                    problems.append('%dpx %s: JS error %s' % (W, f, e))
                for x in bad:
                    problems.append('%dpx %s: failed request %s' % (W, f, x))
                for x in d['broken']:
                    problems.append('%dpx %s: broken image %s' % (W, f, x))
                if d['sideways']:
                    problems.append('%dpx %s: page scrolls sideways' % (W, f))
                if args.shots and W in (390, 820, 1440):
                    pg.screenshot(path=os.path.join(ROOT, '_shots', '%s_%d.png' % (f[:-5], W)), full_page=True)
            pg.close()
        b.close()
    httpd.shutdown()

print('pages: %d   images: %d (unused: %d)   external links: %d' % (len(pages), len(assets), len(unused), len(external)))
if unused:
    print('unused images (not an error):', ', '.join(unused[:10]) + (' ...' if len(unused) > 10 else ''))
if problems:
    print('PROBLEMS (%d):' % len(problems))
    for x in problems:
        print('  ' + x)
    sys.exit(1)
print('OK: no problems found')
