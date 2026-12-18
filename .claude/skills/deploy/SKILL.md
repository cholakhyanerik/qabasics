---
name: deploy
description: Deploy qabasics to Cloudflare Pages by direct upload with wrangler (no GitHub Actions), and connect the custom domain once Erik has bought it. Use when the site changed and should go live, or when the domain is ready.
---

# Deploy to Cloudflare Pages

Rules: `.claude/rules/deploy.md`.
1. `uv run pytest`, `uv run build.py`, `uv run scripts/checks.py all` → green; open the three languages locally.
2. `npx wrangler@latest whoami` → not logged in: ask Erik to run `npx wrangler@latest login` once (only he can log in).
3. First time: `npx wrangler@latest pages project create qabasics --production-branch main`.
   Then every time: `npx wrangler@latest pages deploy site --project-name qabasics --branch main`.
4. Open the printed URL: `/hy/`, `/ru/`, `/en/`, language switch, response headers (`curl -sI <url>/hy/`).
5. `qabasics.com` bought → Cloudflare dashboard → Pages → the project → Custom domains → add apex + `www` redirect.
6. Record the live URL in `README.md` and CHANGELOG; tell Erik (his private notes track it too).
