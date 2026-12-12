#!/usr/bin/env python3
"""Fill each built page with its rendered HTML so content shows before JavaScript runs
(faster first paint, readable by search engines). Needs Playwright:
    pip install playwright && python3 -m playwright install chromium
Skips (with a warning) if Playwright is missing: the site still works, it just renders in the browser."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from _server import serve  # noqa: E402

out_dir = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, '_site'))
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print('WARNING: Playwright not installed; skipping prerender (site still works).')
    sys.exit(0)
pages = sorted(f for f in os.listdir(out_dir) if f.endswith('.html') and f != '404.html')
httpd, base = serve(out_dir)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1440, 'height': 900})
    for f in pages:
        path = os.path.join(out_dir, f)
        s = open(path, encoding='utf-8').read()
        if '<!--PRERENDER-->' not in s:
            continue
        pg.goto(base + f, wait_until='load')
        pg.wait_for_function("document.documentElement.classList.contains('dc-ready')", timeout=10000)
        inner = pg.evaluate("document.getElementById('dc-root').innerHTML")
        open(path, 'w', encoding='utf-8').write(s.replace('<!--PRERENDER-->', inner, 1))
    b.close()
httpd.shutdown()
print('prerendered %d pages' % len(pages))
