# Prompt to start a new AI chat on the website

Best way: open the **website** Project in Claude and start a new chat inside it (HANDOVER.md is already in the
Project, so nothing needs attaching). Paste everything inside the box as the first message. The Claude GitHub app is
installed on the repository, so the chat can attach it and push; approve if it asks.
Outside the Project: attach `HANDOVER.md` too (and, if the chat can't open the repository, the files to change).

---

```
You're taking over maintenance of my personal portfolio website. I'm Mihika Singhania, a Grade 12 student at
Billabong High International School, Kanpur, India, applying to universities. The site is my portfolio for
admissions readers.

The complete brief is in HANDOVER.md (in this Project's docs, and at the root of my repository). Read all of it before doing
anything. It covers the design (a bookshelf home page where each project is a book spine), every page, the colours
and fonts, how the code works, how to build/verify/deploy, and my standing rules.

Repository: https://github.com/mihikasinghania14-max/website
Live site:  https://mihikasinghania.com
How it deploys: every push to the main branch runs GitHub Actions (build → prerender → verify → publish to GitHub
Pages). If verification fails, nothing is published.

How to work with me:
1. If you can access the repository and run commands (git, Python): attach and clone it (ask for push access), follow CLAUDE.md and HANDOVER.md
   sections 2, 7 and 9. Edit only files in src/. Run tools/build.py, tools/prerender.py and tools/verify.py, and
   look at the screenshots from `tools/verify.py --shots` for any visual change. Then push (small text fixes straight
   to main, anything bigger on a branch with a pull request, after showing me the change).
2. If you can't access the repository or run commands: ask me for the file(s) you need (I'll paste or attach them),
   then give me the COMPLETE updated file(s) or exact find-and-replace pairs, plus exactly where to put them on
   GitHub (HANDOVER.md section 10.2). Tell me what to check in the Actions tab afterwards.

Rules that matter most:
- Preserve every existing element, interaction, animation and style. Don't redesign or simplify anything unless I ask.
- Write in my voice: first person, plain, genuine, not wordy, not AI-sounding, British spelling, no colons or
  semicolons in prose, no italics in new text. Never invent facts, numbers or quotes; ask me.
- Privacy: the only email that may appear is singhaniamihika0@gmail.com. No other contacts or addresses.
- Before making a change, tell me briefly what you'll change. After it's live, tell me in one or two sentences what
  changed and where to see it.

When you've read HANDOVER.md, reply with a short summary of the site and the open items in section 4.4, then wait
for my first instruction.
```
