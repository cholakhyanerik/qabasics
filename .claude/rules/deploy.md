---
paths:
  - "site/**"
  - "build.py"
  - "pyproject.toml"
  - ".claude/skills/deploy/**"
trigger: model_decision
description: "Cloudflare Pages, domain, DNS, response headers, cache, Web Analytics and their traps. Read before deploying or changing build.py, pyproject.toml, app/templates/_headers.txt or site/**."
---

# Deploy: Cloudflare Pages, domain, headers (rules 9, 11, 16)

- **Hosting:** Cloudflare Pages, **direct upload** from the laptop: `uv run build.py` (Flask → static `site/`), then
  `npx wrangler@latest pages deploy site --project-name qabasics`.
  No Pages Git integration and no GitHub Actions (rule 11): the build needs uv + Python 3.15, and direct upload keeps every
  deploy a conscious step after the checks.
- **Login:** `npx wrangler@latest whoami`; not logged in → Erik runs `npx.cmd --yes wrangler@latest login` once (browser).
  `npx.cmd`, because he types it in PowerShell, and a new Windows blocks `npx.ps1` there (script policy `Restricted`; tested 2027-01-01).
  Never store an API token in a file.
- **Domain:** `qabasics.com` — Erik's, Cloudflare Registrar (bought 2026-12-18, ≈ $11.17/yr, auto-renew, Cloudflare nameservers).
  Pages → Custom domains → `qabasics.com` (Cloudflare made `CNAME @ → qabasics.pages.dev`, proxied). `www`: proxied
  `A www 192.0.2.1` (placeholder) + Redirect Rule (wildcard) `http*://www.*` → `https://${2}`, 301, preserve query string.
  The dashboard warns "may not apply to http" for `http*` — ignore and deploy (tested: http and https www → 301).
  `SITE_URL = https://qabasics.com`; `qabasics.pages.dev` stays reachable but sends `X-Robots-Tag: noindex`.
  Other TXT records: `google-site-verification=…` (Search Console, keep), `yandex-verification: …` (Yandex Webmaster,
  added 2026-12-30, keep: deleting it loses the verified rights), `v=spf1 -all` and `_dmarc`
  `v=DMARC1; p=reject; sp=reject; adkim=s; aspf=s;` — the domain sends no mail, so nobody can send mail "from" it.
- **Trap (2026-12-18):** a domain looked up before it was registered stays "not found" in the laptop's / ISP's DNS cache
  for a while (`curl: (6) Could not resolve host`). Test with `curl --doh-url https://cloudflare-dns.com/dns-query …`
  before debugging; `ipconfig /flushdns` needs an admin shell. The home router (`192.168.15.1`) cached it too: Chrome showed
  `DNS_PROBE_FINISHED_NXDOMAIN`, Firefox (its own secure DNS) opened the site. Fix for Erik: Chrome → Settings → Security →
  Use secure DNS → Cloudflare, then `chrome://net-internals/#dns` → Clear host cache (or wait / restart the router).
- **Headers:** template `app/templates/_headers.txt` → route `/_headers` → frozen to `site/_headers` (also `robots.txt`,
  `sitemap.xml` from `SITE_URL`). `/*`: CSP `default-src 'none'` + `'self'` for scripts, styles, fonts, images (no inline
  script, style or handler — tested) + the one external source `https://static.cloudflareinsights.com/beacon.min.js/`
  (Web Analytics, see below), `nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`, COOP, HSTS.
  Cache: HTML = Pages' default (`public, max-age=0, must-revalidate`, compressed at the edge) — never `no-transform`
  (tested); every rule that sets `Cache-Control` detaches it first (tested); CSS / JS linked as `file?v=<content hash>` (`bust_cache` in `app/__init__.py`)
  → 1 year immutable; fonts 1 year immutable (rename a font file when it changes; no `?v` — the preload URL must equal
  the CSS one); other static 1 day. Trap (2026-12-18): fixed names + 1 h cache let Chrome pair new HTML with an old
  `style.css` → the theme button broke. ⚠ Pages **joins** a header set by several matching rules with commas → a narrower
  rule detaches first (`! Cache-Control`), and it must come after the broader rule. Once `SITE_URL` is the own domain, the
  template adds `X-Robots-Tag: noindex` for `qabasics.pages.dev` (no duplicate in search).
- **Web Analytics (Erik, 2026-12-18 — the only third-party script).** The `qabasics.com` zone (not `pages.dev`) injects the
  beacon (automatic setup) and email obfuscation (`/cdn-cgi/…email-decode.min.js`, same origin) into every HTML page,
  404 included — only for browser user agents: plain `curl` shows neither (send a Chrome `User-Agent` + `Accept: text/html`).
  The beacon URL is `…/beacon.min.js/v<hash>` → the CSP source must end with `/` (a path without `/` matches exactly and
  blocks it — tested in headless Chrome). Data: `POST /cdn-cgi/rum` on our domain → `connect-src 'self'` is enough.
  History: 1.7.2 hid the beacon with `no-transform` (lost compression); 1.8.0 allows it instead. Stats: dashboard →
  Analytics & Logs → Web Analytics → `qabasics.com`, or
  without Erik (next point). Always run Lighthouse and the console check on `qabasics.com`.
- **Reading the numbers without Erik (2027-01-01):** Claude Code's Cloudflare connector, read only. `GET /accounts/{id}/rum/site_info/list`
  → `site_tag` of `qabasics.com`; `POST /graphql` → `rumPageloadEventsAdaptiveGroups`, filter `siteTag`, `datetime_geq`, `datetime_lt`, `bot: 0`,
  fields `sum { visits }`, `avg { sampleInterval }`, `dimensions { refererHost requestPath }`.
  ⚠ Data older than about 7 days is a 1-in-10 sample (`sampleInterval` 10: numbers in tens, a source with a few visits may be missing, and two
  queries differ) → read within a week of the event. Ask in ranges of a week or less and keep `sampleInterval` next to the number.
  Referers: LinkedIn `www.linkedin.com`, `com.linkedin.android`, `lnkd.in`; Instagram `l.instagram.com`; TikTok `tiktok.com` (expected, not seen yet); `qabasics.com` = inside the site.
  Gemini has no connector → leave the number for the next Claude Code session.
- **Search engines** (both verified by TXT records, see Domain): Google Search Console, Domain property, sitemap submitted as the **full URL**
  `https://qabasics.com/sitemap.xml` (2026-12-18); «Couldn't fetch» with an empty «Last read» = not read yet. Yandex Webmaster: sitemap added
  2026-12-30; it stays in «Processing queue» even when processed → don't submit it again; Reindex pages: 150 URLs a day. New page → request
  indexing in both (Erik's logins).
- **404:** `site/404.html` (route `/404.html`, three languages, `noindex`) — without it Pages serves the home page with 200
  for any unknown URL (soft 404). `connect-src 'self'` stays in the CSP: Lighthouse reads `/robots.txt` from the page.
- **Before every deploy:** `uv run pytest` and `uv run scripts/checks.py all` green; the three languages opened locally
  (`uv run flask --app app run --debug` for development, `uv run -m http.server -d site 8000` for the built output).
