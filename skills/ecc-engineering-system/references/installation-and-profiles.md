# ECC installation, profiles, and troubleshooting

Verified against ECC v2.2.3. Requirements: **Node.js ≥ 18**; Claude Code
**≥ 2.1** and Git on `PATH` for the plugin path.

> Path convention: bare paths like `rules/`, `hooks/`, `scripts/` refer to the **ECC repository**, not to this skill package.


---

## 1. Pick exactly one install path

Stacking paths is the #1 source of "hooks fire twice" and "skills not found".

### A. Claude Code plugin (recommended for Claude Code users)

```bash
# guided
npx ecc-universal@2.2.3 setup

# or native marketplace flow
/plugin marketplace add affaan-m/ECC
/plugin install ecc@ecc
```

Same plugin, same result. Scope (`user` / `project` / `local`) and hook profile
are chosen during setup.

### B. Selective install (when you want a subset)

```bash
npx ecc-universal@2.2.3 install --profile developer --target claude
npx ecc-universal@2.2.3 install --profile full --target claude --enable-hooks
npx ecc-universal@2.2.3 install --target claude --skills tdd-workflow,security-review
npx ecc-universal@2.2.3 install --target claude-project --profile minimal   # ./.claude
```

Always preview first — the planner is read-only:

```bash
npx ecc-universal@2.2.3 plan --profile core --target claude
npx ecc-universal@2.2.3 catalog profiles
npx ecc-universal@2.2.3 catalog components --family language
npx ecc-universal@2.2.3 consult "security reviews for a node api"
```

### C. From a clone

```bash
git clone https://github.com/affaan-m/ECC.git && cd ECC
bash ./install.sh --target claude --profile developer --enable-hooks
# Windows: pwsh -File .\install.ps1 --target claude --profile developer --enable-hooks
```

`install.sh` runs `npm install --ignore-scripts` on first use (pure-JS deps, no
native build).

---

## 2. Profiles (7)

| Profile | Modules | Use when |
|---|---|---|
| `minimal` | 5 | Low-context; rules, agents, commands, platform configs, quality workflows, **no hooks** |
| `opencode` | 3 | OpenCode default; hooks excluded on purpose (`--modules hooks-runtime` to opt in) |
| `core` | 6 | Minimal harness baseline **with** hooks |
| `developer` | 9 | Default engineering profile — most users |
| `security` | 7 | Security-heavy work |
| `research` | 9 | Research, synthesis, publishing |
| `full` | 34 | Everything classified |

Under the hood: **47 install modules** and **93 user-facing components** with
per-target support (`claude`, `claude-project`, `codex`, `cursor`, `copilot`,
`antigravity`, `opencode`, `codebuddy`, `joycode`, `qwen`, `zed`, `hermes`,
`openclaw`, `kimi`, `adal`, `gemini`).

Target semantics that matter:

- `claude` → `~/.claude/` (honours `CLAUDE_CONFIG_DIR` if set)
- `claude-project` → `./.claude/` (per project, checked in or local)
- Rules land under `rules/ecc/`, skills stay **flat** under `skills/` (Claude Code
  loads direct children only — never nest under `~/.claude/skills/ecc/`)
- `--enable-hooks` is required whenever the selected profile materialises hooks

---

## 3. Installed locally: what to check

```bash
claude plugin list --json                 # plugin installs
ecc list-installed                        # install-state files
ecc doctor                                # drift + missing managed files
ecc repair                                # restore drifted/missing files
ecc status                                # state store summary
ecc uninstall                             # remove only ECC-managed files
```

ECC tracks its own files by stable ID in an install-state file, so uninstall and
repair never touch your own settings.

---

## 4. Troubleshooting matrix

| Symptom | Cause | Fix |
|---|---|---|
| Hooks fire twice | Plugin auto-load **plus** copied `hooks.json` | Delete the copy from `settings.json`; let the plugin load them |
| `Duplicate hooks file detected` | `hooks` declared in `plugin.json` | Remove the `hooks` field (auto-loaded since v2.1) |
| `agents: Invalid input` | `agents` field added to `plugin.json` | Remove it; agents are convention-discovered |
| Skills never trigger | Installed one level too deep | Flatten: `skills/<name>/SKILL.md` |
| Install landed but nothing loads | `CLAUDE_CONFIG_DIR` set, files went to `~/.claude` | Install with `--target claude` on current ECC (honours the env var) |
| Hook fails on Windows | Backslash escaping through `bash.exe -c` | Use shipped hook commands unmodified (they avoid backslashes) |
| Build/typecheck noise after every edit | Post-edit hooks | `ECC_DISABLED_HOOKS=post:edit:typecheck` or use profile `minimal` |
| Context blown out | Too many MCP servers + all rules | `/context-budget`, `/mcp` to disable unused servers, keep < 10 MCPs / < 80 tools |
| Cost climbing | Opus default everywhere | `model: sonnet`, `CLAUDE_CODE_SUBAGENT_MODEL=haiku`, `CLAUDE_CODE_EFFORT_LEVEL=medium` |

More: `docs/TROUBLESHOOTING.md` and `TROUBLESHOOTING.md` in the repo.

---

## 5. Recommended baseline settings

`~/.claude/settings.json`:

```json
{
  "model": "sonnet",
  "env": {
    "CLAUDE_CODE_EFFORT_LEVEL": "medium",
    "CLAUDE_AUTOCOMPACT_PCT_OVERRIDE": "50",
    "CLAUDE_CODE_SUBAGENT_MODEL": "haiku"
  }
}
```

Rationale from ECC's own token guide: `sonnet` covers ~80% of coding tasks at
roughly 60% lower cost; compacting at 50% keeps long sessions coherent;
`haiku` for subagents keeps delegation cheap. Switch to Opus per-task for deep
architecture/debugging, not as the default.
