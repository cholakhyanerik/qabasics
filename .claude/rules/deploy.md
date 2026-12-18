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
- **Domain:** `qabasics.com` — Erik's, Cloudflare Registrar (bought 2026-12-18, ≈ $11.17/yr, auto-renew, Cloudflare nameservers).
  Pages → Custom domains → `qabasics.com` (Cloudflare made `CNAME @ → qabasics.pages.dev`, proxied). `www`: proxied
  `A www 192.0.2.1` (placeholder) + Redirect Rule (wildcard) `http*://www.*` → `https://${2}`, 301, preserve query string.
  The dashboard warns "may not apply to http" for `http*` — ignore and deploy (tested: http and https www → 301).
  `SITE_URL = https://qabasics.com`; `qabasics.pages.dev` stays reachable but sends `X-Robots-Tag: noindex`.
  Other TXT records: `google-site-verification=…` (Search Console, keep), `v=spf1 -all` and `_dmarc`
  `v=DMARC1; p=reject; sp=reject; adkim=s; aspf=s;` — the domain sends no mail, so nobody can send mail "from" it.
- **Trap (2026-12-18):** a domain looked up before it was registered stays "not found" in the laptop's / ISP's DNS cache
  for a while (`curl: (6) Could not resolve host`). Test with `curl --doh-url https://cloudflare-dns.com/dns-query …`
  before debugging; `ipconfig /flushdns` needs an admin shell. The home router (`192.168.15.1`) cached it too: Chrome showed
  `DNS_PROBE_FINISHED_NXDOMAIN`, Firefox (its own secure DNS) opened the site. Fix for Erik: Chrome → Settings → Security →
  Use secure DNS → Cloudflare, then `chrome://net-internals/#dns` → Clear host cache (or wait / restart the router).
- **Headers:** template `app/templates/_headers.txt` → route `/_headers` → frozen to `site/_headers` (also `robots.txt`,
  `sitemap.xml` from `SITE_URL`). `/*`: CSP `default-src 'none'` + `'self'` for scripts, styles, fonts, images (no inline
  script, style or handler — tested), `nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`, COOP, HSTS.
  Cache: HTML = `/*` `public, max-age=0, must-revalidate, no-transform` (Pages' default + `no-transform`, see trap below),
  every `/static/*` rule detaches it first (tested); CSS / JS linked as `file?v=<content hash>` (`bust_cache` in `app/__init__.py`)
  → 1 year immutable; fonts 1 year immutable (rename a font file when it changes; no `?v` — the preload URL must equal
  the CSS one); other static 1 day. Trap (2026-12-18): fixed names + 1 h cache let Chrome pair new HTML with an old
  `style.css` → the theme button broke. ⚠ Pages **joins** a header set by several matching rules with commas → a narrower
  rule detaches first (`! Cache-Control`), and it must come after the broader rule. Once `SITE_URL` is the own domain, the
  template adds `X-Robots-Tag: noindex` for `qabasics.pages.dev` (no duplicate in search).
- **Trap (2026-12-18): the zone rewrites HTML.** On `qabasics.com` (not on `pages.dev`) Cloudflare injects the Web Analytics
  beacon (`static.cloudflareinsights.com`, automatic setup) and email obfuscation (`/cdn-cgi/…email-decode.min.js`) — only
  for browser user agents, so plain `curl` does not show it (send a Chrome `User-Agent` + `Accept: text/html`). The CSP
  blocked the beacon → console error, Best Practices 92. `no-transform` on pages stops every rewrite, but also edge
  compression (HTML 13 KB instead of 4 KB; Lighthouse still 100) and email obfuscation; 404s at unknown paths still get the
  beacon. Clean fix = turn off Web Analytics for the site (or allow it in the CSP) → LND-26. Always run Lighthouse on
  `qabasics.com`, not only on `pages.dev`.
- **404:** `site/404.html` (route `/404.html`, three languages, `noindex`) — without it Pages serves the home page with 200
  for any unknown URL (soft 404). `connect-src 'self'` stays in the CSP: Lighthouse reads `/robots.txt` from the page.
- **Before every deploy:** `uv run pytest` and `uv run scripts/checks.py all` green; the three languages opened locally
  (`uv run flask --app app run --debug` for development, `uv run -m http.server -d site 8000` for the built output).
