# ECC Engineering System — Skill

**Version:** 1.0.0 · **License:** MIT · **Source:** [affaan-m/ECC](https://github.com/affaan-m/ECC) v2.2.3

An Agent Skill that turns Claude into a disciplined ECC operator: it routes work
to the right specialist, enforces the `plan → test → implement → review → verify →
remember → improve` loop, and knows ECC's hooks, profiles, and install surface.

## What's inside

| File | What it gives you |
|---|---|
| `SKILL.md` | The operating doctrine, ECC loop, routing table, gates, quality bar |
| `references/skill-catalog.md` | All **314** ECC skills, grouped by domain |
| `references/agents.md` | All **71** subagents with model and purpose |
| `references/commands.md` | All **98** slash commands |
| `references/hooks-and-safety.md` | Hook graph, GateGuard, profiles, env controls |
| `references/installation-and-profiles.md` | Install paths, 7 profiles, troubleshooting matrix |
| `references/workflow-playbooks.md` | 8 end-to-end playbooks with verification gates |
| `references/skill-authoring-contract.md` | How to write/validate skills that ECC accepts |
| `references/repo-analysis.md` | Verified census, test results, risk register |
| `scripts/validate_skill.py` | Pre-upload validator (frontmatter, size, secrets, refs) |

## Install

**Claude.ai / Claude Desktop:** Settings → Capabilities → enable code execution →
Customize → Skills → Upload skill → select the ZIP.

**Claude Code:** unzip into `~/.claude/skills/` (user) or `.claude/skills/` (project)
so the path is `skills/ecc-engineering-system/SKILL.md`.

**Claude API:** upload the ZIP via the Skills endpoint (≤ 30 MB, SKILL.md at the
folder root or one level down).

## Verify before uploading

```bash
python3 scripts/validate_skill.py . --strict
```

Expected: `RESULT: PASS (0 errors, 0 warnings)`.

## Design notes

- SKILL.md stays at ~262 lines; detail is pushed into `references/` so the body
  loads fast and the catalogue only loads when needed.
- Every count and name was generated from the repository (frontmatter parsing),
  not estimated from prose.
- No network calls, no downloads, no bundled binaries. The skill is pure
  instructions + one optional Python validator.
