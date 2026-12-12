# Instructions for AI agents working in this repository

This is Mihika Singhania's portfolio website (GitHub Pages). **Read `HANDOVER.md` before your first change.**

## Workflow (every change)
1. Edit only files in `src/` (pages: `src/pages/*.dc.html`, images: `src/assets/`, phone tweaks: `src/phone/*.css`).
   Never edit `_site/` (generated).
2. `python3 tools/build.py && python3 tools/prerender.py && python3 tools/verify.py` → must print `OK`.
   First time: `pip install -r requirements.txt && python3 -m playwright install chromium`.
3. For visual changes run `python3 tools/verify.py --shots` and look at `_shots/<Page>_390.png`, `_820.png`, `_1440.png`.
4. Commit with a clear message. Push to `main` deploys automatically (Actions → "Build and deploy").
   For bigger changes use a branch + pull request (CI checks it without deploying) and show the owner first.
5. After adding pages or images: `python3 tools/catalog.py` (updates `notes/`).

## Non-negotiables (details in HANDOVER.md §3)
- Preserve every existing element, interaction and style. No redesigns or "simplifications" unless asked.
- Her voice: first person, plain, genuine, not wordy, no AI-sounding phrasing, British spelling,
  no colons/semicolons in prose, no italics in new text. Never invent facts. "We taught" for Edunomix.
  Never "awareness" for Safe Darshan. Never mention IIT or Keerthana.
- White backgrounds, beige `#F7F6F1` panels, no grain/badges/intro animations/polaroid effects,
  no white or beige book covers (except Head Girl). Logo tiles 60×36 white.
- Privacy: only singhaniamihika0@gmail.com may appear; no other emails, phones or addresses.
  No copyrighted characters/logos as artwork (e.g. no Triwizard Cup).
- Template holes are dotted lookups only (`{{ a.b }}`), no expressions. Links in sources are `Name.dc.html`.
- Keep page height in sync in both places (root `height:` and `data-props` `"height"`).
- Don't push if verify fails. Undo with `git revert`.
