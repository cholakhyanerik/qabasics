# qabasics

Landing page for Erik Cholakhyan's online QA lessons (manual testing, automation and AI) — AM / RU / EN, Cloudflare Pages.

## Status
- Version: see `VERSION` (history in CHANGELOG). Page texts: `docs/content.<lang>.md`.
- Repo: https://github.com/cholakhyanerik/qabasics (public).
- **Live:** https://qabasics.com/ (AM · RU · EN), since 2026-12-18.
- On the page: study plan, prices and discount package, final project, schedule and payment, two articles per language.
- Statistics: Cloudflare Web Analytics, no cookies. Search: Google and Yandex; the `www` and `qabasics.pages.dev` copies stay out.
- Promotion: one LinkedIn post (`docs/posts.md`) and one Story (`docs/ads.md`) published; Reels and Google Ads later.
- Next: `Tasks.md` — epics, one per session.

## Stack
- Python 3.15.3 managed with **uv** · Flask 3.1 · Jinja2 3.1 · Flask-SQLAlchemy 3.1 (SQLAlchemy 2.1) · Frozen-Flask 1.0 · pytest 9.
- Front end: plain HTML, CSS, vanilla JavaScript — no Angular / React / Vue. Only third-party script: the Cloudflare Web Analytics beacon.
- The Flask app is frozen to static HTML and hosted on Cloudflare Pages.

## Structure
- `app/` — Flask app: models, views, `content/<lang>.json`, articles in `content/articles/<lang>/<slug>.json`, Jinja `templates/`, `static/`.
- Pages: `/<lang>/` (landing) and `/<lang>/articles/<slug>/` (articles, same slug in every language).
- `build.py` — freezes the site to `site/` (git-ignored); the app seeds its in-memory database from `app/content/`.
- `tests/` — pytest. `scripts/checks.py` — guard rails (`all`, `sync`, `session-start`, `post-edit`, `clean`).
- `pyproject.toml`, `uv.lock`, `.python-version` — the uv project. `docs/` — ad text, allowed facts, ad image, Reels / Stories ad scripts (`ads.md`), social posts (`posts.md`: published log + drafts on hold).
- `.githooks/pre-commit` — blocks personal data and rule breaks before every commit (the repo is public).
- `CLAUDE.md` = `AGENTS.md` = `GEMINI.md` — one text of rules for Claude Code and Gemini (Antigravity); `.agents/` points Gemini to `.claude/`.
- `.claude/` — rules, skills (`session-start`, `deps-check`, `finish-task`, `deploy`), agents (`site-reviewer`, `translator`), hooks.

## Clean computer

From an empty computer to the running site. Git and uv are enough to run it, the rest is for work on it.
Steps 3–5 and the checks were run on a freshly installed Windows 11 on 2027-01-01.

| Program | Version | What for |
|---|---|---|
| Git | 2.46 or newer | the code, the commit hook |
| uv | 0.13.15 or newer | Python packages and every command |
| Python | 3.15.3 | the site and its tests; uv downloads it if the system has none |
| GitHub CLI | any recent, checked with 2.108 | sign in, clone, push |
| Node.js | 22.19 or newer, now 26.15.1 | only to deploy (`npx wrangler@latest`) |
| Chrome or Edge | any | only for `scripts/og.py`, the sharing pictures |
| VS Code with the Claude Code extension, or Antigravity | any | the agent |
| Google Drive | any | the private copy, only for the owner |

Commands for PowerShell, in this order:

1. Programs. Then close PowerShell and open it again:

   ```powershell
   winget install Git.Git astral-sh.uv Python.Python.3.15 GitHub.cli OpenJS.NodeJS.LTS Google.Chrome Microsoft.VisualStudioCode Google.Antigravity Google.GoogleDrive
   ```

2. The owner signs in to Google Drive and waits until the folder `G:\My Drive\dev` opens. The last command below signs in to GitHub:
   answer `Y` about Git, press Enter, paste the code into the page that opens (it is already in the clipboard).

   ```powershell
   code --install-extension anthropic.claude-code
   gh auth login --web --clipboard --git-protocol https
   ```

3. The code. The folder must be called `qabasics`: the private copy is found by this name. Where it lies on the owner's computer:
   `POSLE-FORMATIROVANIYA.txt` on the Drive, step 3. Without a GitHub account: `git clone https://github.com/cholakhyanerik/qabasics`.

   ```powershell
   gh repo clone cholakhyanerik/qabasics
   cd qabasics
   ```

4. Only for the owner: the private copy, before anything else creates files here (it ends with `[OK]`), and the name for commits,
   the same as in the history.

   ```powershell
   uv run --no-project python "G:/My Drive/dev/private_sync.py" restore .
   git config --global user.name "$(git log -1 --format=%an)"
   git config --global user.email "$(git log -1 --format=%ae)"
   ```

5. Git hooks and packages, then start the site: http://127.0.0.1:5000/hy/ (Ctrl+C stops it).

   ```powershell
   git config core.hooksPath .githooks
   uv sync
   uv run flask --app app run --debug
   ```

Everything works when:
- `/hy/`, `/ru/` and `/en/` open;
- `uv run pytest` ends with `passed`, without `failed`;
- `uv run build.py` says `built … URL(s) into site/`;
- `uv run scripts/checks.py all` says `all checks OK`.

To work on it: `code .` → Claude Code, or open the folder in Antigravity and trust it (its hooks stay off until then).
Only to deploy, once: `npx.cmd --yes wrangler@latest login` (the owner, in the browser); `npx.cmd wrangler@latest whoami` then shows the account.
In PowerShell it is `npx.cmd`: a new Windows does not let PowerShell run the script behind plain `npx`.

## Use (uv only)
- Develop: `uv run flask --app app run --debug` → http://127.0.0.1:5000/hy/
- Test: `uv run pytest` · Check: `uv run scripts/checks.py all`
- Make the rules files and subagent twins equal: `uv run scripts/checks.py sync [CLAUDE.md]`
- Sharing previews: `uv run scripts/og.py` (after changing `meta.og`) · Instagram Story picture: `uv run scripts/og.py story` → `docs/assets/story-hy.png`
- Build: `uv run build.py` · Deploy: `npx wrangler@latest pages deploy site --project-name qabasics --branch main`
- Dependencies: `uv add <pkg>` · `uv add --dev <pkg>` · `uv remove <pkg>` · `uv tree --outdated` · `uv lock --upgrade`

## Licences
- Fonts: IBM Plex Sans (© IBM) and Noto Sans Armenian (© The Noto Project Authors), SIL Open Font License 1.1 —
  texts in `app/static/fonts/OFL-*.txt`; WOFF2 subsets from Fontsource 5.3.1.

## Rules
- Project rules 1–20: `CLAUDE.md`. No personal data on the site except Erik's published contacts (`app/content/contact.json`); texts follow the "reader's benefit" rule; uv for everything Python.
