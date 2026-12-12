#!/usr/bin/env python3
"""Create a new project page from src/templates/ProjectPage.dc.html.

    python3 tools/new_page.py Hackathon --title "City Hackathon" --kicker "Coding · Team" \
        --summary "One or two plain sentences." --spine-bg "#1E2A55" --spine-accent "#E9B730" \
        --spine-text "#F4F3EF" --fact "Result=Winners" --fact "Team=Four" --fact "When=March 2026" \
        --image hackathon.jpg --image-alt "The team holding the trophy"

Then: put the image in src/assets/, link the page from the Shelf / Index / Awards (see HANDOVER.md, section 7, recipe 7),
run tools/build.py, tools/prerender.py and tools/verify.py, and fix the page height if verify or the preview shows a gap."""
import argparse, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument('slug', help='file name without extension, letters/digits only, e.g. Hackathon')
ap.add_argument('--title', required=True)
ap.add_argument('--kicker', default='Project')
ap.add_argument('--summary', default='')
ap.add_argument('--spine-bg', default='#1E2A55')
ap.add_argument('--spine-accent', default='#E9B730')
ap.add_argument('--spine-text', default='#F4F3EF')
ap.add_argument('--spine-label', default=None)
ap.add_argument('--fact', action='append', default=[], help='Label=Value, up to three')
ap.add_argument('--image', default='')
ap.add_argument('--image-alt', default='')
ap.add_argument('--image-ratio', default='4/3')
ap.add_argument('--height', type=int, default=1100)
a = ap.parse_args()
if not re.fullmatch(r'[A-Za-z][A-Za-z0-9]*', a.slug):
    sys.exit('slug must be letters/digits, starting with a letter')
dst = os.path.join(ROOT, 'src', 'pages', a.slug + '.dc.html')
if os.path.exists(dst):
    sys.exit('%s already exists' % dst)
s = open(os.path.join(ROOT, 'src', 'templates', 'ProjectPage.dc.html'), encoding='utf-8').read()
facts = (a.fact + ['=', '=', '='])[:3]
vals = {'TITLE': a.title, 'KICKER': a.kicker, 'SUMMARY': a.summary, 'SPINE_BG': a.spine_bg,
        'SPINE_ACCENT': a.spine_accent, 'SPINE_TEXT': a.spine_text, 'SPINE_LABEL': a.spine_label or a.title,
        'IMAGE': a.image, 'IMAGE_ALT': a.image_alt, 'IMAGE_RATIO': a.image_ratio, 'HEIGHT': str(a.height)}
for n, f in enumerate(facts, 1):
    k, _, v = f.partition('=')
    vals['FACT%d_LABEL' % n], vals['FACT%d' % n] = k, v
for k, v in vals.items():
    s = s.replace('__%s__' % k, v.replace('&', '&amp;').replace('<', '&lt;') if k not in ('IMAGE_RATIO',) else v)
s = s.replace('<!-- Project page template. tools/new_page.py fills the __TOKENS__. Copy blocks from other pages for more sections. -->\n', '')
if not a.image:
    s = re.sub(r'<section style="display:grid;grid-template-columns:200px minmax\(0, 620px\);gap:64px"><div></div><figure.*?</figure></section>', '', s, flags=re.S)
open(dst, 'w', encoding='utf-8').write(s)
print('created', os.path.relpath(dst, ROOT))
