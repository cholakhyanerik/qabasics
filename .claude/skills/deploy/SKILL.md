---
name: deploy
description: Deploy qabasics to Cloudflare Pages by direct upload with wrangler (no GitHub Actions), and check the live domain qabasics.com. Use when the site changed and should go live.
---

# Deploy to Cloudflare Pages

Rules: `.claude/rules/deploy.md`.
1. `uv run pytest`, `uv run build.py`, `uv run scripts/checks.py all` → green; open the three languages locally.
2. `npx wrangler@latest whoami` → not logged in (always so on a new computer): ask Erik to run `npx.cmd --yes wrangler@latest login` once (only he can log in).
   The OAuth token can expire between two commands; non-interactive shells cannot refresh it → ask Erik again.
3. First time (done 2026-12-18): `npx wrangler@latest pages project create qabasics --production-branch main --force`
   (wrangler ≥ 4.17x delegates `pages` commands to Workers unless the Pages project exists; `--force` only for this one call).
   Then every time: `npx wrangler@latest pages deploy site --project-name qabasics --branch main`.
4. Open the printed URL: `/hy/`, `/ru/`, `/en/`, language switch, response headers (`curl -sI <url>/hy/`).
5. Check `https://qabasics.com/hy/`, `/ru/`, `/en/` (200), `https://www.qabasics.com/` (301 → apex) and that `pages.dev` sends
   `X-Robots-Tag: noindex`; domain setup and the DNS-cache trap: `.claude/rules/deploy.md`.
   Right after a deploy a page can answer 522 for ~20 s while it propagates: wait and re-check before debugging.
   Lighthouse mobile on `qabasics.com` itself, not only `pages.dev`: the zone can inject scripts (trap in `deploy.md`).
6. Record the live URL in `README.md` and CHANGELOG; tell Erik (his private notes track it too).
