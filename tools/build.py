#!/usr/bin/env python3
"""Build the static site from src/ into _site/ (or the folder given with --out).

    python3 tools/build.py            # build into _site/
    python3 tools/build.py --out dist # build somewhere else

Sources (edit these, never the built output):
  src/pages/*.dc.html   one file per page, in the "DC" template format (see HANDOVER.md)
  src/phone/<Page>.css  optional phone-only overrides for that page (below 760px)
  src/assets/           every image; pages refer to them as assets/<file>
                        (older pages use /_blob/<id>, which is rewritten to assets/<id>.<ext>)
  src/static/           runtime + site frame files copied as-is (dc-lite.js, stage.js, site.css,
                        404.html, favicons)
"""
import argparse, html, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import mobile  # noqa: E402

SRC = os.path.join(ROOT, 'src')
SITE_NAME = 'Mihika Singhania'
DESCRIPTION = ('Mihika Singhania: research, social justice projects, product design and art. '
               'I build for people who don’t show up in the data.')
HOME = 'Shelf'  # Shelf.dc.html becomes index.html


def page_name(dc_file):
    """File name of the built page."""
    base = dc_file[:-len('.dc.html')]
    return 'index.html' if base == HOME else base + '.html'


def page_link(dc_file):
    """Address used in links: clean, without .html (GitHub Pages serves Name.html for /Name).
    The home page is ./ (the site root)."""
    base = dc_file[:-len('.dc.html')]
    return './' if base == HOME else base


def asset_index():
    idx = {}
    for f in os.listdir(os.path.join(SRC, 'assets')):
        stem = f.rsplit('.', 1)[0]
        idx[stem] = f
    return idx


def rewrite(text, assets, problems, page):
    def blob(m):
        i = m.group(1)
        if i not in assets:
            problems.append('%s: no file for /_blob/%s in src/assets' % (page, i))
            return m.group(0)
        return 'assets/' + assets[i]
    text = re.sub(r'/_blob/([0-9a-f]{32})', blob, text)
    # links between pages: Name.dc.html -> Name (Shelf -> ./)
    def link(m):
        if not os.path.exists(os.path.join(SRC, 'pages', m.group(0))):
            problems.append('%s: link to a page that does not exist: %s' % (page, m.group(0)))
        return page_link(m.group(0))
    text = re.sub(r'\b([A-Za-z0-9_-]+)\.dc\.html', link, text)
    # links to other websites open in a new tab (her request, 13 Dec 2026); mailto and page links are unchanged
    def new_tab(m):
        tag = m.group(0)
        if not re.search(r'\shref="https?://', tag) or re.search(r'\starget=', tag):
            return tag
        return tag[:-1] + ' target="_blank" rel="noopener">'
    text = re.sub(r'<a\b[^>]*>', new_tab, text)
    return text


def parse(path):
    s = open(path, encoding='utf-8').read()
    title = re.search(r'<title>(.*?)</title>', s, re.S)
    lang = re.search(r'<html[^>]*lang="([^"]+)"', s)
    helmet = re.search(r'<helmet>(.*?)</helmet>', s, re.S)
    if '</helmet>' not in s or '</x-dc>' not in s:
        raise SystemExit('%s: missing <helmet> or </x-dc>' % path)
    body = s[s.index('</helmet>') + len('</helmet>'):s.index('</x-dc>')]
    m = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', s, re.S)
    logic = m.group(1).strip() if m else 'class Component extends DCLogic { renderVals() { return {}; } }'
    return dict(title=html.unescape(title.group(1).strip()) if title else 'Untitled',
                lang=lang.group(1) if lang else 'en',
                helmet=helmet.group(1) if helmet else '', body=body, logic=logic)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=os.path.join(ROOT, '_site'))
    args = ap.parse_args()
    out_dir = os.path.abspath(args.out)
    if os.path.exists(out_dir):
        shutil.rmtree(out_dir)
    os.makedirs(out_dir)
    for f in os.listdir(os.path.join(SRC, 'static')):
        shutil.copy(os.path.join(SRC, 'static', f), os.path.join(out_dir, f))
    shutil.copytree(os.path.join(SRC, 'assets'), os.path.join(out_dir, 'assets'))
    open(os.path.join(out_dir, '.nojekyll'), 'w').write('')
    assets = asset_index()
    problems = []
    pages = sorted(f for f in os.listdir(os.path.join(SRC, 'pages')) if f.endswith('.dc.html'))
    for f in pages:
        p = parse(os.path.join(SRC, 'pages', f))
        body = rewrite(p['body'], assets, problems, f)
        helmet = rewrite(p['helmet'], assets, problems, f)
        logic = rewrite(p['logic'], assets, problems, f)
        m = re.search(r'<div style="([^"]*)"', body)
        if not m:
            raise SystemExit('%s: the page must start with a root <div style="width:1440px;height:Npx;...">' % f)
        style = m.group(1)
        bg = re.search(r'background(?:-color)?:\s*([^;]+)', style)
        bg = bg.group(1).strip() if bg else '#FFFFFF'
        h = re.search(r'(?:^|;)\s*height:\s*(\d+)px', style)
        # The page grows with its content instead of clipping at the canvas height.
        new_style = re.sub(r'(^|;)\s*height:\s*\d+px', r'\1min-height:%spx' % (h.group(1) if h else '900'), style, count=1)
        body = body[:m.start()] + '<div class="dc-page" style="' + new_style + '"' + body[m.end():]
        body, phone_css = mobile.transform(body, f)
        extra = os.path.join(SRC, 'phone', f.replace('.dc.html', '.css'))
        if os.path.exists(extra):
            phone_css += '\n' + open(extra, encoding='utf-8').read()
        name = page_name(f)
        # Tab titles: a <title> that already names her is used as-is (Shelf, Index, Gallery, About);
        # every other page (projects, Awards) shows just her name, as she asked.
        full_title = p['title'] if 'Mihika' in p['title'] else SITE_NAME
        logic_js = logic.replace('</script', '<\\/script')
        doc = f'''<!doctype html>
<html lang="{p['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(DESCRIPTION)}">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(DESCRIPTION)}">
<meta property="og:type" content="website">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="favicon-32.png" type="image/png" sizes="32x32">
<link rel="icon" href="favicon-16.png" type="image/png" sizes="16x16">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<style>html,body{{background:{bg}}}</style>
<link rel="stylesheet" href="site.css">
{helmet.strip()}
<style>
/* phone layout (below 760px), generated by tools/mobile.py plus src/phone/{f.replace('.dc.html', '.css')} */
{phone_css}
</style>
<script src="stage.js"></script>
</head>
<body data-page="{f[:-8]}">
<div class="dc-stage" id="dc-stage"><div id="dc-root"><!--PRERENDER--></div></div>
<template id="dc-tpl">{body}</template>
<script src="dc-lite.js"></script>
<script>
{logic_js}
DCMount(Component);
</script>
<script src="sounds.js"></script>
</body>
</html>
'''
        open(os.path.join(out_dir, name), 'w', encoding='utf-8').write(doc)
    print('built %d pages, %d asset files -> %s' % (len(pages), len(assets), out_dir))
    if problems:
        print('PROBLEMS:')
        for x in problems:
            print('  ' + x)
        sys.exit(1)


if __name__ == '__main__':
    main()
