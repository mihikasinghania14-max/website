# HANDOVER: Mihika Singhania's personal website

This file is the complete brief for anyone (a person or an AI assistant) who picks up this project with no access to
the conversations it came from. Read it fully before changing anything. Everything needed is in this repository.

Last updated: 13 December 2026.

---

## 1. What this is

**Owner:** Mihika Singhania, a final-year (Grade 12) student at Billabong High International School, Kanpur, India.
She is applying to universities. The site is her portfolio for admissions readers: research, social-justice projects,
product design, art, school leadership, roles and internships, awards.

**Site promise / one-line introduction (her words):** "I build for people who don't show up in the data."

**The idea of the design:** the home page is a **bookshelf**. Every project is a book spine (or an object: a pencil, a
binder, a chess knight, an easel, a gumball-machine trophy, a race bib) standing on two wooden shelves. You "pull one
off the shelf" to open its page. A second way in is the **Index**, a stack of coloured filing-cabinet folders. Then the
**Gallery** (her artwork) and **About**.

**Where it lives:**
- Source and tooling: this GitHub repository (account `mihikasinghania14-max`).
- Live site: **https://mihikasinghania.com** (her own domain), served by GitHub Pages and built/deployed automatically
  by `.github/workflows/deploy.yml` on every push to `main`. Repository: `mihikasinghania14-max/website`.
- Origin: the pages were designed in a Claude Design canvas (artifact "Personal website mockups",
  `https://claude.ai/code/artifact/8d76e20d-51b3-4924-9abf-f7110e5b0825`). **This repository is now the master copy.**
  Do not assume the canvas is reachable or up to date. If the owner edits the canvas again, its `.dc.html` files can be
  copied into `src/pages/` (format in section 6) and rebuilt.

---

## 2. Quick start (for an agent with a shell and git)

```bash
git clone https://github.com/mihikasinghania14-max/website.git && cd website
pip install -r requirements.txt && python3 -m playwright install chromium   # once
python3 tools/build.py && python3 tools/prerender.py && python3 tools/verify.py   # must end with "OK"
python3 tools/preview.py      # http://127.0.0.1:8000 to look at it
# edit files in src/ ... rebuild + verify ... then:
git checkout -b change/<short-name>; git add -A; git commit -m "..."; git push -u origin HEAD   # open a PR, or merge to main
```
Pushing to `main` deploys. A pull request runs the same build and checks without deploying.

**Without a shell** (plain chat): see section 10.2.

---

## 3. Standing rules from the owner (follow these every time)

### Voice and writing
- Write prose in **her voice**: first person, plain, genuine, specific. Not wordy, not "AI-sounding", not cringe,
  no hype words, no repeating the same information twice on a page.
- **Paraphrase**; do not paste long quotes.
- **Avoid colons (:) and semicolons (;) in prose.** (Labels, dates and data rows are fine.)
- **British spelling** (colour, organise, programme, centre, "maths").
- Use "**we taught**" (not "I taught") for Edunomix. **Never use the word "awareness"** for Safe Darshan.
- **Avoid italics** in new text (the Index was explicitly de-italicised). Existing italic captions in the Gallery stay.
- Do not mention **IIT** or **Keerthana** anywhere.
- INSEF is **2026**.
- Never invent achievements, numbers, dates or quotes. Ask her.

### Visual
- Not gimmicky. No "Claude vibe": no grain/noise textures, no status flags or "live" badges, no intro animation,
  no polaroid/tape effects (she finds them cringe).
- **Pure white page backgrounds** (`#FFFFFF`); boxes/panels in beige **`#F7F6F1`**.
- Captions are not needed on every photo. Keep pages simple and clean.
- For photos with people in them, **zoom out** (do not crop tightly to faces).
- Logo tiles are **60×36, white background**, 1px border `rgba(17,17,17,.16)`.
- **No white or beige book covers on the shelf** (exception: Head Girl's newspaper "The Column" style spine).
- Keep the paintbrush cursor (section 5.9).

### Privacy and safety
- Public contact email is **singhaniamihika0@gmail.com** (she chose to show it). **Never show
  mihika.singhania.14@gmail.com.** No home address, no phone numbers.
- Keep verification contacts from her documents off the site. "louveroptic" details are confidential (the reflector is
  shown only as "Louver-Optic reflector" with its public facts).
- Do not edit the content of official certificates. Artworks and certificates carry a "© Mihika Singhania" watermark;
  keep it on new ones.
- Faces: for official school photos (Head Girl, Mosaic of Us) she said **do not blur anything**. Her own face is
  blurred in one Safe Darshan photo at her request. Children in the Upcycling Camp photos are blurred. When in doubt,
  ask before publishing a child's face or name.
- Copyrighted designs: she asked several times to use the Harry Potter **Triwizard Cup** for "All awards". It was
  declined as a Warner Bros design; the replacement is an original gumball-machine trophy. Do not add the Triwizard Cup
  or other copyrighted characters/logos as artwork.

---

## 4. Site map and every page

Live filenames are `<Name>.html` (the Shelf is `index.html`), shown in the address bar without `.html` (e.g. `mihikasinghania.com/Redline`). Sources are `src/pages/<Name>.dc.html`.

Tab titles: Shelf "Mihika’s Shelf", Index "Mihika’s Folders", Gallery "Mihika’s Gallery", About and every project page / Awards "Mihika Singhania", 404 "Not Found!". Rule in `tools/build.py`: a `<title>` containing "Mihika" is used as-is, any other page shows "Mihika Singhania".
`notes/PAGES.md` (generated) lists every page's headings and outside links; `notes/ASSETS.md` lists every image.

### 4.1 Main pages (top navigation on each: Shelf · Index · Gallery · About, plus the sound button)
| Page | Source | What it is |
|---|---|---|
| Shelf (home, tab title "Mihika’s Shelf") | `Shelf.dc.html` → `index.html` | Header "THE SHELF · 2009–NOW", h1 "I build for people who don't show up in the data.", side note "Pull one off the shelf. Want to talk about any of these? singhaniamihika0@gmail.com" (mailto). Two shelves of books/objects grouped and labelled. A hover bar at the bottom shows category, title, one line and an "Open it" link for whatever is hovered. Shelf/Index pill switch top right. |
| Index (tab "Mihika’s Folders") | `Index.dc.html` | Dark page (`#101010`). Seven coloured folder tabs, all closed by default; click one to open it. Each open folder has a big name, a blurb, "See them on the shelf" and a table of entries (No., Title, Role, Year, →). Data lives in the page's logic (array `F`). |
| Gallery (tab "Mihika’s Gallery") | `Collage.dc.html` → `Collage.html` | "I like art". 16 artworks in rows; click one for a full-screen viewer with ← → and ×. Data in the logic (array `D`: src, title, medium, alt). |
| About (tab "Mihika Singhania") | `About.dc.html` | h1 = the one-liner; paragraph about leftovers and Hot Wheels; Based in Kanpur, India; Studying at Billabong High International School, Kanpur; buttons Write to me (mailto with subject "Hello from your website"), Resume ↗ (her Google Drive resume, opens in a new tab), LinkedIn, ORCID; seven overlapping pencils of different heights labelled Fig. A1–A7 (LaTeX, Python, GIS mapping, AutoCAD, YOLOv8, Photoshop, MCMC diagnostics in red) on a small shelf, caption "Fig. A — Tools I use most." |
| Awards | `Awards.dc.html` | "All awards", reached from the gumball trophy. 15 cards, three per row, each with a mini book spine and "open its book →" link (WaveSparks has no link). |

### 4.2 The shelf contents (left to right)
Layout note (12 Dec 2026): so both shelves and the hover line fit in one laptop screen (about 1440×780), the two
rows of objects are drawn at 88% (`transform:scale(0.88)` with `transform-origin:0 100%` on each row, rows widened to
1509px / 1491px so they still span the full width, groups spread with `justify-content:space-between`). Planks are
7px + 29px, group labels are 11.9px (they show at ~10.5px), the hover bar title is 30px, and the page height is 1042px.
The header and the big line above are unchanged. Keep these when adding objects to the shelf.
**Top shelf** (groups with a small label under each):
- *Social justice*: **Project Redline** (red binder, reflector glow) · **Safe Darshan** (saffron binder, mandala).
- *Research*: **RSI India** (IISc / 2026 top panel) · **Inference** (navy, upright title, P(θ|x)) · **Environmental Justice** (green contour map, Space Grotesk).
- *Product design*: **Motley** (pink `#F4A6CB` pencil).
- *School & leadership*: **Head Girl** (newspaper "The Column" style, the one light cover allowed) · **The Mosaic of Us** (tiled, Bricolage Grotesque).
- **Chess knight** (black image, flat base, tilts on hover) → Chess page.
- **Awards stack** (horizontal bands): Emergent Ventures Grant · RSI Outstanding Paper · Top in India IGCSE Business · High Achievement IGCSE D&T · Duke of Edinburgh Gold · Yatayat Maah Kanpur Police · Cambridge Science Gold · World Scholar's Cup Top 2% · INSEF Finalist · ARSSDC 2nd Runner-up · U17 Girls Chess Champion.

**Bottom shelf:**
- *Roles & internships*: Edunomix (navy banknote) · The Pickl Club (`#9DB52A`, flat ball) · CEEW (terracotta, 4 dots) · ZNotes (indigo spiral) · Stanford Code in Place · World Science Scholars (night sky) · Youthtopia (gradient) · Young4STEM.
- **LARPing** (purple, Press Start 2P, two dice).
- **Gallery** easel holding a painting → Gallery page.
- **Upcycling Camp** (green `#4FB35A` pencil).
- **All awards**: hand-drawn gumball-machine trophy (red cap, handles, red base) → Awards page.
- **Race bib** "Scraping By 6174" → Running page.

### 4.3 Project pages (each has a "Back to the shelf" pill, its own mini spine, and a bottom "← Back to the shelf")
| Page | File | Key content |
|---|---|---|
| Project Redline | `Redline` | Road safety: YOLOv8 rear-reflector detector, 850 hand-annotated night images, 700+ reflectors fitted, ~30% fewer near-misses, 32 traffic officers; Kanpur Police posts; Louver-Optic reflector render (Kanpur Nagar Nigam distributing from winter 2027); nominations Diana Award and PM Rashtriya Bal Puraskar (**results pending**); Hindi pledge. |
| Safe Darshan | `SafeDarshan` | Crowd safety at temples. Reach "15 districts · 50 temple trusts". "Science, inside faith" box with bold line "Rangoli (patterns in coloured rice) became the queue markers." Manual photos (her face blurred in the Ayodhya one), manual quotes in Hindi + English, emails from ISKCON Lucknow and Sri Vigneswara Swamy Devasthanam, Ainavilli. Full district list and a 50-item temple list in four columns. |
| RSI India | `RSI` | Research Science Initiative India at IISc (CEE), mentor Prof. Arvind Ayyer; Outstanding Written Presentation; WION coverage; leads to Inference. |
| Bayesian Inference | `Inference` | Paper "Bayesian Inference in Partially Observed Critical Systems", arXiv:2610.35973; Emergent Ventures grant line (**EV link still `#`, pending**); RobStat Symposium 2027 abstract accepted (ISI Kolkata logo, Feb 2027); video; key result CV = 1/√(2m); Links & recognition incl. conferences (RobStat, BayesComp 2027, JSM 2027); **Copy BibTeX** button (copies a real entry). |
| Environmental Justice | `WhoPays` | Kanpur tannery belt, ZLD, shared effluent plants; Mayor of Kanpur pledge; arXiv + SSRN papers; Non-Trivial fellowships and certificates; Journal of Circular Economy invitation with a small cropped email (first line blurred, contact details removed). |
| LARPing | `LARPing` | Interview-based essay and game on paid "evidence of merit"; five interviewees. (No public link to the essay/game yet.) |
| Motley | `Motley` | Furniture from factory offcuts; built at VISAAVAA Industries, Lucknow; patent pending; VISAAVAA logo; maker portfolio (Google Drive link). |
| Head Girl | `HeadGirl` | Head Girl 2026–27; what I changed (A-Level Further Maths, exam gaps, The Mosaic of Us); AND grid: TEDxBHIS, Basketball captain, Theatre (Friar Laurence, Romeo and Juliet in the style of Bertolt Brecht), Track and field; photos incl. cast photo next to the Mosaic sign photo. |
| The Mosaic of Us | `MosaicOfUs` | School art festival, founding team, Head of Design, raised over $11,000; Instagram row ("The exhibit’s Instagram") with a Dainik Bhaskar press row under it (12 Dec 2026, Hindi); 01 first edition (20 Dec 2025, 7 photos); 02 This year (12 Dec 2026, competitions, stalls, 8 photos + **one empty "Group photo · to come" tile to fill**). |
| Edunomix | `Edunomix` | Free economics/finance classes, Director, 32 chapters, Ukraine series with VCHYSYA, essay contest, Instagram posts, links. |
| The Pickl Club | `PicklClub` | Pickleball arena brand, Creative Director, $36,000 merch, Franklin Sports partnership. |
| CEEW | `CEEW` | Green Finance Centre research internship, Mar–Jul 2026, internship letter, DPI flow chart. |
| ZNotes | `ZNotes` | Advisor / Partnerships Lead, 530 hours, course "Project Management for Changemakers". |
| Code in Place | `CodeInPlace` | Stanford, Student 2024, Section Leader 2025. |
| World Science Scholars | `WSS` | 1 of 55, 2026–27 cohort, offer letter. |
| Youthtopia | `Youthtopia` | Intern Apr–Aug 2025, blog, certificate, recommendation. |
| Young4STEM | `Young4STEM` | STEM MUN founder/Secretary-General, Asia in Science column, podcast, links. |
| Upcycling Art Camp | `Upcycle` | Mumbai, March 2025, 10 children aged 5 to 12 (faces blurred). |
| Learner Awards | `Cambridge` | Top in India (IGCSE Business) and High Achievement (IGCSE D&T), Bengaluru Jan 2026. |
| Cambridge Science | `CambridgeScience` | Gold 2024 (air filter monitor), Silver 2023 (hydroponics). |
| Duke of Edinburgh | `DofE` | Bronze 2024, Silver 2025, Gold 2026 certificates. |
| World Scholar's Cup | `WSC` | 14th of 1,476 at Dubai 2022 Global Round, 3× regional champion, certificates, photos. |
| IIMUN | `IIMUN` | Best Delegate etc. (Bharatiya Janata Party 2023, Afghanistan 2024, 2025). |
| ARSSDC | `ARSSDC` | Asian Regional Space Settlement Design Competition, second runners-up. |
| Behes | `Behes` | State-level debate, champions Kanpur Round 2023. |
| Mayor's Award | `MayorAward` | Mayor of Kanpur, top learners 2024–25. |
| Coursera | `Coursera` | Four verified certificates (Stanford, Wharton, Yale, Columbia). |
| Chess | `Chess` | U17 Girls state champion three times, 2023 to 2025. |
| Running | `Runner` | Race log, "I famously run without music." |

### 4.4 Open items (things the owner has said will come later)
- Mosaic of Us: the **group photo**. Steps: (1) save the photo as `mosaic-group.jpg` (landscape, about 1600px wide)
  and upload it to `src/assets/`; (2) in `src/pages/MosaicOfUs.dc.html` replace this exact block
  ```html
  <div aria-label="Group photo, to be added" style="grid-column:span 4;grid-row:span 2;background:#F7F6F1;border:1px dashed rgba(17,17,17,.28);display:flex;align-items:center;justify-content:center"><span style="font-family:'Geist Mono',monospace;font-size:11px;letter-spacing:1.5px;text-transform:uppercase;color:#4a4842">Group photo · to come</span></div>
  ```
  with
  ```html
  <img src="assets/mosaic-group.jpg" alt="The Mosaic of Us team together at the 2026 edition" style="grid-column:span 4;grid-row:span 2;width:100%;height:100%;object-fit:cover;object-position:center 40%;display:block">
  ```
  (adjust the alt text to describe the actual photo; `object-position` moves the crop up/down). Commit; it deploys.
- About: **Resume** button opens the PDF in Drive. She wants it to open the Drive folder "Resume" instead
  (`https://drive.google.com/drive/folders/1yjihrsHKO_usHYxfQYtJ197GRcyXxjPb`) so she can swap the file later. Switch
  only once that folder is shared as "Anyone with the link · Viewer" (it was private on 12 Dec 2026). Both are owned by
  her other Google account, which Drive can show to signed-in viewers; she was offered hosting the PDF on the site instead.
- Inference: **Emergent Ventures** link `href="#"` (two places) → the grant page.
- Redline: Diana Award / Bal Puraskar "result pending".
- Safe Darshan: district for Vedadri is written as "Krishna" (her words). Since 2022 it is officially **NTR district**; ask if she wants it changed. "Uttar Pradesh Parishad" spelling was never confirmed.

---

## 5. Design specification

### 5.1 Canvas and layout
- Every page is designed on a **1440px-wide** canvas. The root element is
  `<div style="width:1440px;height:Hpx;position:relative;overflow:hidden;...">`.
  On the live site the build turns `height` into `min-height`, so pages grow with content; H is the designed height.
- Content column: `main` with `max-width:1200px;margin:0 auto` (Awards uses 1328px). Header padding `20px 56px`.
- Project page hero: a two-column grid `200px | 1fr` (left: back pill + mini spine; right: kicker, h1, summary, facts grid of three).
- Section headers: number in mono + h2 in Newsreader 40px with a top rule `1px solid #111111`.
- Link rows ("Links & recognition"): grid `60px | 1fr | auto` with a 60×36 white logo tile, title, mono sub-line, "View ↗"/"↗".

### 5.2 Typography (Google Fonts, linked in each page's `<helmet>`)
- **Newsreader** (serif, 500): headings, titles, h1 (54–64px), section h2 (40px).
- **Geist** (sans 400–600): body text 15–17px, line-height 1.55–1.65, colour `#2b2a26`.
- **Geist Mono** (400–500): labels, kickers, nav, captions: 10–12px, uppercase, letter-spacing 1–1.5px, colour `#4a4842`.
- **Archivo** (wide, 800, `font-stretch:125%`): the "MIHIKA SINGHANIA" wordmark (17px, uppercase), Index h1.
- Spine-specific display fonts: Anton, Caveat, Yellowtail, UnifrakturMaguntia, Libre Barcode 39 Text, Bricolage Grotesque
  (Mosaic), Space Grotesk (Environmental Justice), Press Start 2P (LARPing), Noto Sans Devanagari (Hindi text).

### 5.3 Colours
- Ink `#111111`, secondary text `#4a4842`, body `#2b2a26`, muted `#6b6860`, page `#FFFFFF`, panels `#F7F6F1`,
  hairlines `rgba(17,17,17,.10–.18)`, link hover `#2747E8`.
- Shelf planks `#E4E1D9` (top edge, 8px) and `#D9D6CD` (front, 34px, soft shadow).
- Index: page `#101010`, text `#ECEBE6`, link hover `#F2DE4B`; folder colours Research `#2747E8`, Social justice
  `#0E8F62`, Product design `#F4A6CB`, School & community `#F2DE4B`, Roles & internships `#6A3FD8`, Awards `#D7263D`,
  Off the clock `#9CCBEF`.
- Accent red `#D7263D` (paintbrush tip on links, MCMC pencil). Other spine colours are per object; reuse a spine's
  colours on its page's mini spine.

### 5.4 Shared components (copy these blocks from an existing page)
- **Header**: wordmark link (to the Shelf), nav (current page gets a 6px dot and `aria-current="page"`), round 44px sound button.
- **Back to the shelf pill** (`class="toshelf"`): beige pill with ← and four tiny coloured book bars; the arrow nudges on hover.
- **Mini spine**: 24×190 coloured block with vertical label (`class="v"` = `writing-mode:vertical-rl`) and two accent bands.
- **Facts grid**: three columns, each a top rule + mono label + value.
- **Figure**: image in a `#F7F6F1` box with 12px padding for certificates; plain for photos.
- **Link row** (`class="lr"`): lifts slightly on hover.
- **Cross-reference mini book** (`class="mbook"`): a small spine plus "open its book →" linking to another page.
- **Bottom nav**: centred "← Back to the shelf" above a hairline.

### 5.5 Interactions
- Shelf: hovering a spine lifts it 10px and updates the hover bar (state `hov`); the knight tilts, the trophy rises,
  the bib tilts; award bands slide left 8px. Spines drop in once on load (`.da`/`.db` keyframes); disabled under
  `prefers-reduced-motion`.
- Index: folder tabs rise 3px on hover; clicking toggles the folder (state `open`); table rows highlight on hover.
- Gallery: click opens the viewer (state `open`), ← → cycle, × closes.
- Inference: Copy BibTeX copies an entry and the label becomes "Copied".
- Sound button: turns the interface sounds on/off (section 5.7); the choice is remembered across pages.
- Images are not draggable/selectable (`pointer-events:none` on `img`) as light protection of her work.

### 5.6 Responsive behaviour (live site only; the design itself is desktop)
- **≥1440px**: page centred at 1440px.
- **760–1439px**: the whole page is scaled with CSS `zoom` (set by `src/static/stage.js`), identical layout.
- **<760px (phones)**: `html.dc-phone` is set and a phone layout applies: generated rules from `tools/mobile.py`
  (grids to one or two columns, rows wrap, big padding/type/widths reduced, absolutely placed blocks join the flow)
  plus hand-written overrides in `src/phone/<Page>.css`. On the Shelf each shelf wraps onto several shorter shelves
  at 62% size (no sideways scrolling; each wrapped line gets its own plank from the groups' `::after`, labels are
  centred under their group) and the hover bar is hidden; About's pencils are shown at 50% under the text; the Index folders stack
  with a staggered tab offset and a compact table; the Gallery shows full-width images and a fixed viewer.
  Add `class="m-keep"` to an element to exclude it (and its children) from the generated phone rules.

### 5.7 Sounds
`src/static/sounds.js` (added to every page by the build) makes very quiet, very short sounds with the Web Audio API.
No audio files, nothing copied (she asked for Mario Kart sounds; those are Nintendo's recordings and were not used).
Off by default; the header's round sound button turns them on and the choice is stored in `localStorage` (`ms-sound`).
Browsers allow sound only after the visitor has clicked, tapped or pressed a key on the site. Clicking through from another page counts, so hover sounds work straight away. On a page opened by typing the address or reloading, Chrome usually allows it too once she has used the site before; otherwise one click anywhere unlocks it. `play()` waits for the audio to wake up (`resume()`) rather than dropping the sound, and `pointerdown`/`touchstart` also unlock it. Test with Playwright using `--autoplay-policy=document-user-activation-required`; `window.__sfx.played` logs what played.
- Shelf books/binders/pencils/easel (`.sp`, hover): soft wooden tick
- Chess knight (`.knight`, hover) and the Chess page (on first click): **chess move**, a piece set down on a board (her request)
- Gumball trophy (`.trophy`, hover): tiny rattle · Race bib (`.bib`, hover): two soft start beeps
- Index folder tab (click): paper flick · Gallery open/next/previous/close: soft click · Turning sound on: one short chirp
Volume is set by `master.gain.value` (0.55) and each sound's `peak`. Keep them subtle.

### 5.8 Animations
Only the subtle ones listed in 5.5. No intro animation (owner rule).

### 5.9 Cursor
Every page's `<helmet>` ends with the "paintbrush cursor" CSS: a data-URI SVG brush, black tip by default, red
(`#D7263D`) tip on links/buttons, reset to the normal cursor on touch devices (`@media (hover:none)`). Keep it on new pages.

### 5.10 Favicon
Her own logo: a navy cursive "m" on a jagged yellow/orange textured shape (`src/static/favicon*.png`, `favicon.ico`,
`apple-touch-icon.png`).

---

## 6. How the code works

### 6.1 Repository layout
```
HANDOVER.md            this file          CLAUDE.md / AGENTS.md   short rules for AI agents
README.md              overview           INIT_PROMPT.md          prompt to start a new AI chat
src/pages/*.dc.html    page sources (edit these)
src/phone/*.css        phone-only overrides per page
src/assets/            all images (169 files, named by id; new ones can have any name)
src/static/            dc-lite.js, stage.js, site.css, 404.html, favicons (copied as-is)
src/templates/ProjectPage.dc.html   starting point for new pages
tools/build.py         src -> _site (static site)
tools/mobile.py        generates phone rules
tools/prerender.py     writes rendered HTML into each page (needs Playwright)
tools/verify.py        checks links, images, JS errors, sideways scroll at 390/820/1440/1920px
tools/preview.py       local server for _site
tools/new_page.py      scaffold a new project page
tools/catalog.py       regenerate notes/PAGES.md and notes/ASSETS.md
notes/                 generated catalogues
canvas/canvas.json     the original canvas board layout (reference only)
.github/workflows/deploy.yml   CI: build, prerender, verify, deploy to Pages
_site/                 build output (ignored by git; never edit)
```

### 6.2 The page format (`.dc.html`)
```html
<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Page title</title>...</head><body>
<x-dc>
<helmet> <link ...google fonts...> <style> ...page CSS incl. paintbrush cursor... </style> </helmet>
<div style="width:1440px;height:1060px;position:relative;overflow:hidden;color:#111111;background-color:#ffffff">
   ...markup with inline styles...
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1440,"height":1060}}'>
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { soundOn: false }; }
  renderVals() { return { soundOn: this.state.soundOn, soundOff: !this.state.soundOn,
    soundLabel: this.state.soundOn ? 'Turn sound off' : 'Turn sound on',
    toggleSound: () => this.setState({ soundOn: !this.state.soundOn }) }; }
}
</script></body></html>
```
Template rules (implemented by `src/static/dc-lite.js`):
- `{{ name }}` / `{{ a.b }}` holes: dotted lookups only, no expressions (compute in `renderVals()`).
- `<sc-if value="{{ cond }}">…</sc-if>` and `<sc-for list="{{ items }}" as="item">…{{ item.x }} {{ $index }}…</sc-for>`.
- Events: `onClick="{{ fn }}"`, `onMouseEnter="{{ fn }}"` (any `onXxx`), where `fn` comes from `renderVals()`.
- `this.setState({...})` re-renders; the DOM is patched in place (no reloads, animations don't restart).
- Links between pages are written `Name.dc.html`; the build rewrites them to clean addresses: `Name` (no `.html`; GitHub Pages serves `Name.html` for `/Name`, and old `.html` links keep working) and `./` for the Shelf. The build stops with an error if a link points to a page that doesn't exist.
- Images: `/_blob/<32-hex id>` (canvas style) is rewritten to `assets/<id>.<ext>`; or write `assets/<file>` directly.
- Keep styles inline (that is how the design is authored); shared classes go in the page's `<helmet><style>`.

### 6.3 Build output
Each page becomes `_site/<Name>.html` containing: the prerendered HTML (inside `#dc-root`), the original template in
`<template id="dc-tpl">`, the generated phone CSS, `dc-lite.js` and the page's logic class, which mounts and takes over.
Pages work with JavaScript off (static prerender) and fully with it on.

### 6.4 Dependencies
- Live site: none besides Google Fonts. No frameworks, no npm packages.
- Tooling: Python 3.10+ (standard library) and, for prerender/verify, `playwright` + Chromium. CI installs them.

---

## 7. Editing recipes

Always: edit `src/`, then `python3 tools/build.py && python3 tools/prerender.py && python3 tools/verify.py`,
look at it (`tools/preview.py` or `verify.py --shots` → `_shots/*_390.png`, `*_820.png`, `*_1440.png`), then commit.

1. **Change text**: find it in `src/pages/<Page>.dc.html` (search for a phrase) and edit in place. Keep her voice rules.
2. **Replace or add an image**: put the file in `src/assets/` (JPEG for photos, ~1600px long side, quality ~85; PNG for
   screenshots/logos). Reference it as `assets/<file>` in an `<img>` with real `alt` text and an `aspect-ratio`
   matching the file (`width/height`). Remove faces/contacts per the privacy rules first.
3. **Add a link row / recognition item**: copy an existing `class="lr"` block on the same page and change the href, logo,
   title and sub-line.
4. **Add a section to a page**: copy a whole `<section>` from a page with a similar layout; renumber (01, 02…).
5. **Page got longer/shorter**: the live site grows automatically. Update the root `height:Npx` (and `"height":N` in
   `data-props`) to roughly the new content height so there's no large empty gap at the bottom.
6. **Add a new project page**: `python3 tools/new_page.py <Slug> --title ... --kicker ... --summary ... --fact "Label=Value" ...`,
   then fill/extend the page, then link it (recipe 7), rebuild, verify.
7. **Link a page from the home and index**:
   - Shelf: copy a spine `<a href="X.dc.html" class="sp" ... onMouseEnter="{{ hoverN }}">…</a>` into the right group,
     change href/label/colours, give it the next free `hoverN`, and append a matching entry
     `["Category", "Title", "One line.", "Slug.dc.html"]` at position N of the `I` array in the Shelf's logic.
     Check the shelf still fits 1440px (verify at 1440 and look at `_shots/index_1440.png`).
   - Index: add `["0N", "Title", "Role", "Year", "Slug.dc.html"]` to the right folder in the `F` array (counts update
     automatically). Max seven folders.
   - Awards: copy an award card and the shelf award band if it's an award.
8. **Phone layout looks wrong on one page**: add rules to `src/phone/<Page>.css` scoped with `html.dc-phone`, using
   `!important` (the page uses inline styles). Or add `class="m-keep"` to opt an element out of generated rules.
9. **Remove something**: delete the block; if it was linked from the Shelf/Index/Awards, remove those links too.
   Never delete files from `src/assets/` unless `tools/catalog.py` shows them unused.
10. **Regenerate catalogues** after adding pages/images: `python3 tools/catalog.py`.

---

## 8. Deployment

- `.github/workflows/deploy.yml` runs on every push to `main`: install Playwright → build → prerender → verify →
  upload → deploy to GitHub Pages. If verify fails the deploy does not happen and the old site stays live.
- One-time setting (owner): repository **Settings → Pages → Build and deployment → Source: GitHub Actions**.
- Manual re-deploy: Actions tab → "Build and deploy" → Run workflow.
- Pull requests run build + verify only (a safe preview check).
- Custom domain **mihikasinghania.com**: set in Settings → Pages → Custom domain (with an Actions deploy no CNAME
  file is needed). DNS at the domain registrar: four `A` records for `@` → 185.199.108.153, 185.199.109.153,
  185.199.110.153, 185.199.111.153 (optional `AAAA` → 2606:50c0:8000::153, 2606:50c0:8001::153, 2606:50c0:8002::153,
  2606:50c0:8003::153), and `CNAME` `www` → `mihikasinghania14-max.github.io`. Then tick "Enforce HTTPS".
  Without the domain the site is at `https://mihikasinghania14-max.github.io/website/`. All paths are relative, so both work.
- **Fallback without Actions**: run the build locally (or use `site-built/` from the backup zip), put the contents of
  `_site/` in a branch/folder and set Pages to "Deploy from a branch".

---

## 9. Safeguards

- **Never edit `_site/`** or other generated output; it is rebuilt from `src/`.
- Work on a branch and open a PR for anything bigger than a text fix; CI verifies the PR. Small text fixes can go to `main`.
- Do not push if `tools/verify.py` is not "OK".
- Keep every existing element, interaction and style unless the owner asks to change it. Do not "simplify" or redesign.
- Show the owner what will change (and screenshots for visual changes) before merging anything non-trivial.
- Undo: `git revert <commit>` and push (the previous site redeploys). The tag `handover-2026-12-12` marks the handed-over state.
- Don't paste access tokens into chats. Use GitHub's own sign-in in the tool you're using.
- Facts: only state what she has told you or what is on the page already. When unsure, ask.

---

## 10. Working with an AI assistant

### 10.1 With repository access (best)
Use an AI tool that can clone and push to GitHub (for example Claude Code connected to her GitHub account). Follow
section 2 and 7, push to a branch or `main`; CI deploys.

### 10.2 In a plain chat (no shell, no repo write access)
1. Give the assistant `HANDOVER.md` and the file(s) to change (download from GitHub: open the file → "Raw" → save,
   or attach from the backup zip).
2. Ask it to return the **complete updated file(s)** (or exact find/replace pairs).
3. On GitHub: open the file → pencil (Edit) → paste → Commit changes (to `main`, or a new branch + PR).
   New images: open `src/assets/` → Add file → Upload files.
4. Watch the Actions tab; a green tick means the site is updated. A red cross means verify found a problem: open the
   run, copy the "PROBLEMS" lines, give them to the assistant.

### 10.3 Things that are easy to get wrong
- Holes are not JavaScript: `{{ a + b }}` does not work.
- In the logic class, links are `"Name.dc.html"` strings, not `.html`.
- The Shelf's `hoverN` numbers must match positions in the `I` array.
- Page height lives in two places (root `height:` and `data-props` `"height"`); keep them equal.
- Google Fonts need the family in that page's helmet `<link>`; most pages already load the common set.
- `aspect-ratio` on images prevents layout jumps; set it to the image's real ratio.
