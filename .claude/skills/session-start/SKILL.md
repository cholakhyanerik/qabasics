---
name: session-start
description: Start-of-session routine for qabasics — hook status, versions and dependencies, Tasks.md review, short briefing to Erik in Russian. Use at the beginning of every landing session, before any other work.
---

# Session start

1. **Checks.** Read the `[site-checks]` line from the SessionStart hook. ERROR or a version warning → fix it now
   (versions: skill `deps-check`). Then `git status` and `git pull --ff-only`: the other agent may have left unfinished work →
   finish and commit it first.
   Then `check` the private copy (CLAUDE.md); files missing because the computer is new → `restore`.
2. **Dependencies (rule 2):** skill `deps-check`, quick part (step 2).
3. **Context:** `Tasks.md` (whole), `CHANGELOG.md` (latest entry), `docs/ad.md` (topics and prices — ask Erik once if the
   live ad changed).
4. **Brief Erik in Russian** (3–5 lines): where we stopped, the next 1–3 cards, what only he can do.
   Then work the board top-down without waiting (rule 12).
