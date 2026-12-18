---
name: session-start
description: Start-of-session routine for qabasics — hook status, versions and dependencies, Tasks.md review, short briefing to Erik in Russian. Use at the beginning of every landing session, before any other work.
---

# Session start

1. **Checks.** Read the `[site-checks]` line from the SessionStart hook. ERROR or a version warning → fix it now
   (versions: skill `deps-check`).
2. **Dependencies (rule 2):** skill `deps-check`, quick part (step 2).
3. **Context:** `Tasks.md` (whole), `CHANGELOG.md` (latest entry), `docs/ad.md` (topics and prices — ask Erik once if the
   live ad changed).
4. **Domain:** while card LND-0 is open, remind Erik to buy `qabasics.com` (≈ $11.17/yr, Cloudflare Registrar).
5. **Brief Erik in Russian** (3–5 lines): where we stopped, the next 1–3 cards, what only he can do.
   Then work the board top-down without waiting (rule 12).
