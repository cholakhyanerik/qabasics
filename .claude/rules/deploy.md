---
paths:
  - "site/**"
  - "build.py"
  - "pyproject.toml"
  - ".claude/skills/deploy/**"
---

# Deploy: Cloudflare Pages, domain, headers (rules 9, 11, 16)

- **Hosting:** Cloudflare Pages, **direct upload** from the laptop: `uv run build.py` (Flask → static `site/`), then
  `npx wrangler@latest pages deploy site --project-name qabasics`.
  No Pages Git integration and no GitHub Actions (rule 11): the build needs uv + Python 3.15, and direct upload keeps every
  deploy a conscious step after the checks.
- **Login:** `npx wrangler@latest whoami`; not logged in → Erik runs `npx wrangler@latest login` once (browser).
  Never store an API token in a file.
- **Domain:** `qabasics.com` (Erik's choice 2026-12-18; ≈ $11.17/yr in Cloudflare Registrar) — Erik buys it, then Pages →
  Custom domains (apex + `www` redirect). Until then the site lives on `qabasics.pages.dev`.
- **Headers:** template `app/templates/_headers.txt` → route `/_headers` → frozen to `site/_headers` (also `robots.txt`,
  `sitemap.xml` from `SITE_URL`). `/*`: CSP `default-src 'none'` + `'self'` for scripts, styles, fonts, images (no inline
  script, style or handler — tested), `nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`, COOP, HSTS.
  Cache: HTML = Pages default (revalidate); CSS / JS linked as `file?v=<content hash>` (`bust_cache` in `app/__init__.py`)
  → 1 year immutable; fonts 1 year immutable (rename a font file when it changes; no `?v` — the preload URL must equal
  the CSS one); other static 1 day. Trap (2026-12-18): fixed names + 1 h cache let Chrome pair new HTML with an old
  `style.css` → the theme button broke. ⚠ Pages **joins** a header set by several matching rules with commas → a narrower
  rule detaches first (`! Cache-Control`), and it must come after the broader rule. Once `SITE_URL` is the own domain, the
  template adds `X-Robots-Tag: noindex` for `qabasics.pages.dev` (no duplicate in search).
- **404:** `site/404.html` (route `/404.html`, three languages, `noindex`) — without it Pages serves the home page with 200
  for any unknown URL (soft 404). `connect-src 'self'` stays in the CSP: Lighthouse reads `/robots.txt` from the page.
- **Before every deploy:** `uv run pytest` and `uv run scripts/checks.py all` green; the three languages opened locally
  (`uv run flask --app app run --debug` for development, `uv run -m http.server -d site 8000` for the built output).
