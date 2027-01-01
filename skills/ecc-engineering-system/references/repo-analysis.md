# ECC repository analysis — full breakdown

Complete read of **`affaan-m/ECC` v2.2.3**, analysed at commit `d2ef268`
(2026-11-06). This document records what the repository actually contains, how it
was verified, and what was fed into the `ecc-engineering-system` skill.

> Path convention: bare paths like `rules/`, `hooks/`, `scripts/` refer to the **ECC repository**, not to this skill package.


---

## 1. Repository at a glance

| Metric | Value |
|---|---|
| Repository size | 71 MB working tree (+34 MB `.git`) |
| Files tracked | 4,701 |
| Markdown | 2,878 files |
| JavaScript | 1,019 files (`scripts/`, `tests/`, adapters) |
| Python | 169 files (`src/llm/`, hook guards, tests) |
| JSON / YAML / TOML | 258 / 80 / 12 |
| License | MIT (OSSw stays free; ECC Pro is the hosted GitHub App) |
| Version | 2.2.3 (`VERSION`, `package.json`, plugin manifests all agree) |
| npm package | `ecc-universal` (Node ≥ 18), plus `ecc-agentshield` |

### The eight core layers

```text
agents/            71 specialized subagents
skills/           314 reusable workflow / knowledge modules (6.4 MB)
commands/          98 legacy slash-command shims (600 KB)
rules/            122 files across 22 stack directories (588 KB)
hooks/              hooks.json graph + memory-persistence + Hermes guards
scripts/           59 hook scripts, 22 CI validators, install/repair/state CLIs (4.4 MB)
manifests/         47 install modules, 93 components, 7 profiles
docs/              34 guides + 26 translated READMEs (16 MB)
```

Supports 16 harness targets: Claude Code (native plugin), Codex, Cursor, OpenCode,
Gemini, Zed, GitHub Copilot, Antigravity, Qwen, Kimi Code, Codebuddy, JoyCode,
Hermes, OpenClaw, Adal, plus a generated `pi/core` skills-only profile.

---

## 2. Verification performed (not assumed)

Everything below was executed on a clean clone in this workspace.

### Install as allowed

```bash
git clone --depth 1 https://github.com/affaan-m/ECC.git
cd ECC && npm install --ignore-scripts --no-audit --no-fund   # 247 packages, exit 0
```

`--ignore-scripts` matches ECC's own installer hardening (blocks preinstall/
postinstall RCE). All ECC dependencies are pure JS — no native build step.

### Test suites run

| Gate | Result |
|---|---|
| `npm run test:validators` | **PASS** — agents, commands, rules, skills, host-compat, hooks, hook schema keys, install manifests, context profiles, carrier closure, no-personal-paths, catalog, command registry |
| `node tests/run-all.js` | **9,429 / 9,433 passed**, 455 of 456 test files green |
| Failing file | `tests/scripts/codex-hooks.test.js` — 4 pre-commit secret-scan cases |
| Root cause of failure | `gitleaks` binary not installed in the sandbox (environmental, not a code defect) |

Validator output worth noting:

- `Validated 832 skill directories` (314 canonical + translated `docs/{locale}/skills/` mirrors)
- `Validated host compatibility for 314 skill directories (410 warnings)` — mostly missing optional `## Anti-Patterns` sections
- `Carrier closure success: 5 layouts x 2 profiles = 10 projections, 3116 planned files, 35/35 relative specifiers resolved, 0 escapes`
- `Catalog counts: agents 71, commands 98, skills 314` — docs match reality

### Catalogue extraction

Frontmatter was parsed programmatically for all 314 skills, 71 agents and 98
commands (`name`, `description`, `model`, `tools`). Result: **zero missing
descriptions, zero agents without a model**. Those parsed descriptions are what
populate `references/skill-catalog.md`, `references/agents.md` and
`references/commands.md` — nothing in them is paraphrased from memory.

---

## 3. Architecture — how the pieces cooperate

```text
              ┌─────────────────────────────┐
   user ─────►│ commands/ (98 shims)        │  keyboard entry point
              │ skills/   (314 workflows)   │  knowledge + procedure
              │ rules/    (122 standards)   │  always-on constraints
              └──────────┬──────────────────┘
                         │ Task tool delegation
                         ▼
              ┌─────────────────────────────┐
              │ agents/ (71 specialists)    │  fresh context per task
              └──────────┬──────────────────┘
                         │ tool calls
                         ▼
              ┌─────────────────────────────┐
              │ hooks/ (27 matchers)        │  deterministic gates
              │ GateGuard, config protect,  │
              │ format/typecheck, learning  │
              └──────────┬──────────────────┘
                         │ observations
                         ▼
              ┌─────────────────────────────┐
              │ instincts → skills/agents   │  continuous-learning-v2
              │ unified-memory vault        │  cross-harness persistence
              └─────────────────────────────┘
```

Key design decision: **skills are the primary surface, commands are migration-era
shims.** Retired short names (`/tdd`, `/e2e`, `/eval`, `/verify`, `/orchestrate`)
live in `legacy-command-shims/` for opt-in only. New workflow development is
supposed to land in `skills/`.

### Selective install engine

`manifests/` drives everything: 47 modules → 93 user-facing components → 7 profiles,
with per-target support matrices and dependency edges. `ecc plan` renders the
operation list without touching disk; `ecc install --dry-run` previews; adapters
(`claude-home`, `claude-project`, `cursor`, `codex`, …) materialise paths. Install
state is tracked by stable IDs so `repair` and `uninstall` only touch ECC-owned files.

### Hook graph

`hooks/hooks.json` is the only executable graph; `hooks/hooks.metadata.json` is a
sidecar with stable IDs and matcher fingerprints (drift is a CI failure). Claude Code
v2.1+ auto-loads `hooks/hooks.json`, so `plugin.json` must **not** declare hooks or
agents — the repo documents this after several fix/revert cycles and guards it with
a regression test.

Notable gates: **GateGuard** (fact-forcing first-touch deny, sensitive-path aware,
subagent-aware), **config-protection** (blocks linter/formatter weakening),
**suggest-compact** (context-size primary signal, not just tool count),
**stop:format-typecheck** (batches format+typecheck once per response instead of
after every edit), **mcp-health-check** (blocks unhealthy MCP calls).

---

## 4. Surface census

| Inventory | Count | Reference |
|---|---|---|
| Skills | 314 | `references/skill-catalog.md` |
| Agents | 71 (44 sonnet, 4 opus, 4 haiku, rest sonnet) | `references/agents.md` |
| Commands | 98 | `references/commands.md` |
| Rules | 122 files / 22 stacks (common, ts, py, go, rust, java, kotlin, swift, cpp, csharp, fsharp, dart, php, ruby, perl, angular, vue, nuxt, react, react-native, web, arkts) | repo `rules/` |
| Hook scripts | 59 | `references/hooks-and-safety.md` |
| Hook matchers | 27 across 9 events | `references/hooks-and-safety.md` |
| MCP server templates | 34 (`mcp-configs/mcp-servers.json`) | repo |
| CI validators | 22 | ECC `scripts/ci/` |
| Test files | 456 JS + 27 Python | `tests/` |

Skill directory shapes: 272 skills are a single `SKILL.md`; 42 carry `references/`,
`scripts/`, `templates/`, `agents/`, `examples/` or fixtures.

---

## 5. Quality findings

### Strengths

1. **Genuinely enforced discipline.** TDD requires executed RED evidence, with
   explicit rules for what does *not* count (syntax errors, unrelated regressions).
2. **Prompt-injection posture.** CLAUDE.md, AGENTS.md and every agent share a
   "Prompt Defense Baseline" treating plans, tool output and fetched pages as
   untrusted data.
3. **Config drift is tested.** Hooks sidecar fingerprints, catalog counts, command
   registry and install manifests all have CI checks with `--check` modes.
4. **Honest documentation of failure modes.** `PLUGIN_SCHEMA_NOTES.md` documents
   undocumented validator behaviour with commit history of each fix/revert.
5. **Progressive disclosure done right.** Skills assume competence, cut prose,
   push detail into `references/`, and warn against context bloat.
6. **Cross-harness parity is mapped, not claimed** — a support matrix distinguishes
   native paths from capability-limited adapters.

### Risks and rough edges (carried into the skill as guardrails)

1. **Validator warnings are tolerated by default.** 410 host-compat warnings and
   many missing `## Anti-Patterns` sections pass CI as WARN — discipline drift is
   possible without `--strict`.
2. **Size is the enemy.** 314 skills + 122 rules + 34 MCP templates will destroy a
   200k window if installed wholesale. This is exactly why `agent-sort`,
   `context-budget` and `config-gc` exist.
3. **Breadth over depth in places.** Some skills cover niche vendor/domain surfaces
   (prediction markets, freight, energy procurement, Itô compute). They are opt-in
   modules, but they inflate the catalogue.
4. **4 tests need external tooling** (`gitleaks`). A contributor without it sees a
   red suite on an otherwise healthy checkout.
5. **Legacy shim era is still visible.** 98 commands described as migration-era
   compatibility — two mental models (commands vs skills) coexist.
6. **Sponsor/partner content is embedded in docs.** Not a defect, but flag it when
   quoting the repo as neutral reference.

---

## 6. What was transferred into the skill

| Skill asset | Source of truth in ECC |
|---|---|
| `SKILL.md` doctrine + loop | README "Why choose ECC", `tdd-workflow`, `verification-loop`, `SOUL.md`, `CLAUDE.md` |
| Routing table | agent/command/skill frontmatter descriptions |
| `references/skill-catalog.md` | generated from 314 `SKILL.md` frontmatters |
| `references/agents.md` | generated from 71 `agents/*.md` frontmatters |
| `references/commands.md` | generated from 98 `commands/*.md` |
| `references/hooks-and-safety.md` | `hooks/hooks.metadata.json`, `hooks/README.md`, CHANGELOG GateGuard entries, README env block |
| `references/installation-and-profiles.md` | `scripts/ecc.js --help`, `install-apply` help, `manifests/*.json`, README install sections, TROUBLESHOOTING |
| `references/workflow-playbooks.md` | `agent-sort`, `configure-ecc`, `verification-loop`, `continuous-learning-v2`, `codebase-onboarding`, README guides |
| `references/skill-authoring-contract.md` | ECC `docs/SKILL-DEVELOPMENT-GUIDE.md`, `CONTRIBUTING.md`, `scripts/ci/validate-skills.js`, `skill-host-compat` |

Deliberately excluded: translations, assets, sponsor links, vendor-specific
workflows, and anything that only makes sense inside the ECC repo itself.

---

## 7. Reproduction commands

```bash
git clone --depth 1 https://github.com/affaan-m/ECC.git && cd ECC
npm install --ignore-scripts --no-audit --no-fund

npm run test:validators        # ~16s  → catalog + validators pass
node tests/run-all.js          # ~13min → 9,429/9,433 (needs gitleaks for 4)

node scripts/ecc.js catalog profiles
node scripts/ecc.js plan --profile core --target claude
node scripts/ecc.js consult "security reviews for a node api"
node scripts/ci/validate-skills.js            # 314 skills
node scripts/ci/validate-skill-host-compat.js # 410 warnings
```

Report generated 2026-11-09 from the checkout in `/home/user/ECC`.
