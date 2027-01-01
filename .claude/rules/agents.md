---
paths:
  - "CLAUDE.md"
  - "AGENTS.md"
  - "GEMINI.md"
  - ".claude/**"
  - ".agents/**"
  - ".githooks/**"
  - "scripts/checks.py"
trigger: model_decision
description: "Setup for both agents, Claude Code and Gemini in Antigravity: rules files, headers, skills, subagents, hooks, memory and traps. Read before changing CLAUDE.md, AGENTS.md, GEMINI.md, .claude/**, .agents/**, .githooks/** or scripts/checks.py."
---

# Two agents, one set of files (rules 13 and 17; since 2026-12-26)

| What | Lives in | Claude Code | Gemini in Antigravity |
|---|---|---|---|
| rules | `CLAUDE.md` = `AGENTS.md` = `GEMINI.md` | reads `CLAUDE.md` | reads both `AGENTS.md` and `GEMINI.md` |
| details | `.claude/rules/*.md` | by itself, for files under `paths:` | `.agents/rules.json`: sees path + `description`, opens the file |
| skills | `.claude/skills/<name>/SKILL.md` | by itself | `.agents/skills.json` |
| subagents | `.claude/agents/<name>.md` | by itself | `.agents/agents/<name>.md`, generated: own header + pointer |
| hooks | `scripts/checks.py` | `.claude/settings.json` | `.agents/hooks.json` (word `agy` in the command) |
| memory | Claude Code's memory folder of this project | auto memory | the SessionStart hook gives the path and `MEMORY.md` |

- **Sync:** the post-edit hook copies an edited rules file to the other two and rebuilds the subagent twins. It does not see edits made by a
  shell command → `uv run scripts/checks.py sync [the right file]` (default: the newest); `all` and pre-commit fail until then.
- **Three equal files, not an import:** Erik asked for the full rules in each. Antigravity loads two of them, so the text stands in its
  context twice: another reason to keep it short.
- **The memory is outside the repo** because the repo is public. Folder: `~/.claude/projects/<path of this folder, every character except
  letters and digits as "-">/memory/`. Never write its exact path or its notes into a file here.
- **Checks** (`checks.py`, tests in `tests/test_agents.py`): three equal files (in the commit too), ≤ 400 lines and ≤ 24,000 bytes; headers of
  rules and skills; twins up to date; no rules or skills in `.agents/`; git hooks switched on (`all`, `session-start`: a clone comes with them off).
- **Twins «out of date» right after cloning** = the files came with CRLF. `.gitattributes` prevents it (Git for Windows sets `core.autocrlf=true`;
  found on the reinstalled laptop, 2027-01-01): don't remove it, and don't «fix» this with `sync`.

## Antigravity traps (CLI 1.6.4, 2026-12-26)
- `trigger: glob` does nothing → every rule has `trigger: model_decision`, and its `description` names the files it covers.
- A rule without a valid `trigger`, or a skill without `name` + `description`, is dropped silently → checked.
- It scans `rules/` one folder deep: a subfolder needs its own line in `.agents/rules.json`.
- A tool name it does not know can hang a subagent → twins get only names from `AGY_TOOLS` in `checks.py`.
- Hooks run in `.agents/` through `cmd`, read JSON on stdin, must print JSON and exit 0; a crashed hook is skipped. `PostToolUse` can only
  replace the tool result (`overwriteResult`), so errors reach Gemini that way.
- Desktop app: hooks and subagents stay off until the folder is trusted (rules and skills work without it). Hooks off → find the memory folder
  by the rule above and run `sync` by hand.
- After an update of either tool: `uv run pytest tests/test_agents.py`, then ask the agent what it loaded.
