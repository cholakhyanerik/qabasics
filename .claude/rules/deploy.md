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
- **Headers** (`app/static/_headers` → copied to `site/_headers` by `build.py`): `Content-Security-Policy` (self only; inline script hashed), `X-Content-Type-Options: nosniff`,
  `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy` (camera, mic, geolocation off),
  long cache for `/static/*`, short for HTML.
- **Before every deploy:** `uv run pytest` and `uv run scripts/checks.py all` green; the three languages opened locally
  (`uv run flask --app app run --debug` for development, `uv run -m http.server -d site 8000` for the built output).
