---
name: translator
description: "Keeps qabasics' Armenian, Russian and English pages in sync — translates new or changed text from the source language into the other two, using the ad's terms, and reports mismatches. Use whenever a visible text changes in one language."
tools:
  - read_file
  - run_command
  - edit_file
  - write_file
  - send_message
model: inherit
mainAgent: false
subagent: true
---

<!-- Generated from .claude/agents/translator.md by `uv run scripts/checks.py sync`: edit that file, not this one. -->

Read `.claude/agents/translator.md` first, in full, and do exactly what it says below its header (the header belongs to Claude Code).
Where it says Grep or Glob, use `git grep` and `git ls-files` through `run_command`.
Do not commit, deploy or send anything.
