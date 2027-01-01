---
name: finish-task
description: Definition of done for every qabasics task — Tasks.md, CHANGELOG, VERSION, README, CLAUDE.md in English, checks, commit and push without asking, cleanup, short report to Erik in Russian. Use right after finishing any task, including small ones.
---

# Finish a task

1. **Bugs found during the task** are already fixed (rule 6).
2. **Tasks.md (rule 5):** every «Done when» of the epic is true → delete the epic. Not true → keep working: an epic is not left half done.
   Only something outside blocks it (Erik's login, a date)? Write what is done and what it waits for, and move it to Waiting.
   Follow-ups go into the epic they belong to; none fits → a new epic (next free `LND-<n>`, update the header).
3. **Docs in English (rule 7):** `CHANGELOG.md` entry (`Added / Changed / Fixed / Removed / Security`);
   `VERSION` = `pyproject.toml` `version` (SemVer: MAJOR — structure; MINOR — new page section, feature or tool; PATCH — fixes, text, deps;
   1.0.0 = all v1.0 epics done and the site live); `README.md` if usage changed (short lists);
   a new program, version or step on a computer → README «Clean computer», then follow the section once in a new clone (rule 20);
   `CLAUDE.md` = `AGENTS.md` = `GEMINI.md` (one text, the hook copies it) only essentials (≤ ~200 lines). New or changed rules, skills,
   subagents → only in `.claude/`; the other agent gets them from there.
4. **Checks:** `uv run pytest`, `uv run build.py`, `uv run scripts/checks.py all` → no errors
   (rules files or subagent twins differ → `uv run scripts/checks.py sync`).
5. **Commit + push, no questions (rule 8):** in this repo: `git add -A`, `git status --short` (no personal files — the repo is
   public), Conventional Commit with scope `site` (Claude Code adds its `Co-Authored-By` line), `git push`.
   A hook failure → fix the cause, never `--no-verify`. Files written from Python: `newline="\n"` (LF only).
6. **Cleanup (rule 10):** `uv run scripts/checks.py clean`; delete scratch files. Git-ignored files or the memory changed in this
   session → `save` the private copy (CLAUDE.md).
7. **Tell Erik in Russian**, 2–4 lines: what was done, the link if deployed, the result of `save`, what is next.
