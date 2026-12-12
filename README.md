# Mihika Singhania · personal website

Source for my portfolio site: a bookshelf of projects, an index, a gallery and an about page.
"I build for people who don't show up in the data."

- **Edit:** files in `src/` (see `HANDOVER.md`, section 7).
- **Build and check locally:** `python3 tools/build.py && python3 tools/prerender.py && python3 tools/verify.py`
  (first time: `pip install -r requirements.txt && python3 -m playwright install chromium`), preview with `python3 tools/preview.py`.
- **Deploy:** push to `main`. GitHub Actions builds, checks and publishes to GitHub Pages
  (one-time setting: Settings → Pages → Source: GitHub Actions).

Full project brief, design specification and procedures: [`HANDOVER.md`](HANDOVER.md).
Starting a new AI chat on this project: [`INIT_PROMPT.md`](INIT_PROMPT.md).
