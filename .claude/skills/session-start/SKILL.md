---
name: session-start
description: Start-of-session routine for qabasics — hook status, versions and dependencies, Tasks.md review, short briefing to Erik in Russian. Use at the beginning of every landing session, before any other work.
---

# Session start

1. **Checks.** Read the `[site-checks]` line from the SessionStart hook. ERROR or a version warning → fix it now
   (versions: skill `deps-check`). Then `git status` and `git pull --ff-only`: the other agent may have left unfinished work →
   finish and commit it first.
   Then `check` the private copy (CLAUDE.md); files missing because the computer is new → `restore`.
   «git hooks are off in this clone» = a new computer too → all steps of README «Clean computer» (rule 20).
2. **Dependencies (rule 2):** skill `deps-check`, quick part (step 2).
3. **Context:** `Tasks.md` (whole), `CHANGELOG.md` (latest entry), `docs/ad.md` (topics and prices — ask Erik once if the
   live ad changed).
4. **Brief Erik in Russian** (3–5 lines): where we stopped, the epic of this session, what only he can do.
   Then take **one epic**, the top one whose start condition is met, and finish it completely without waiting (rules 5, 12).
   None can start → improve the epics, say what each one waits for, and do what Erik asks.
