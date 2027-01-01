---
name: ecc-engineering-system
description: "Operates ECC (Everything Claude Code): routes work to its 71 agents and 314 skills and enforces plan, TDD, review, verify. Use for ecc@ecc, ECC hooks, profiles, instincts."
license: MIT
metadata:
  version: "1.0.0"
  author: "Built from affaan-m/ECC v2.2.3 analysis"
  source: "https://github.com/affaan-m/ECC"
---

# ECC Engineering System

ECC is an operating layer for coding agents: it turns "write me a feature" into
`plan → test → implement → review → verify → remember → improve`, with specialists,
gates, and memory attached to each step. This skill lets you use that system
deliberately instead of hoping the model remembers to be careful.

**Core doctrine — apply this even when ECC is not installed:**

1. **Plan before execute.** Complex work becomes deliberate phases before any file changes.
2. **Prove RED before GREEN.** A test that never ran and failed is not a test.
3. **Review from fresh context.** The context that wrote the code is blind to its own assumptions.
4. **Verify with a gate, not a feeling.** Build, typecheck, lint, tests, diff — evidence or it didn't happen.
5. **Persist what mattered.** Distil sessions into memory, not transcripts.
6. **Optimize the context window. Persist everything else.**

---

## When to Activate

- The user mentions ECC, `ecc@ecc`, `ecc-universal`, Everything Claude Code, ECC hooks, install profiles, instincts, AgentShield, or `/ecc-guide`.
- A task needs end-to-end discipline: feature delivery, refactor, bug fix, PR review, security pass, migration.
- The user asks to set up, trim, repair, or audit their Claude Code / Codex / Cursor agent setup.
- The user wants work converted into a reusable skill, agent, command, or hook.
- A repo must be brought into an engineering standard (tests, review, verification) rather than patched once.

Do **not** activate for one-line questions, pure explanation, or copy edits. ECC's
value is process; applying process to trivia is noise.

---

## Quick orientation (what exists, where it lives)

| Layer | Count | Purpose | Reference |
|---|---|---|---|
| Agents | 71 | Delegated specialists (planning, review, build repair, security, domain) | `references/agents.md` |
| Skills | 314 | Reusable workflows and domain knowledge | `references/skill-catalog.md` |
| Commands | 98 | Legacy keyboard shims — triggers for skills | `references/commands.md` |
| Rules | 122 files, 22 stacks | Always-loaded standards, opt-in per stack | see repo `rules/` |
| Hooks | 27 matchers / 59 scripts | Deterministic gates and automation | `references/hooks-and-safety.md` |
| Install profiles | 7 (over 47 modules, 93 components) | Minimal → full surface, per harness | `references/installation-and-profiles.md` |

If ECC is installed, its files live at `~/.claude/` (or `CLAUDE_CONFIG_DIR`):
`skills/<name>/SKILL.md`, `agents/<name>.md`, `commands/<name>.md`, `hooks/hooks.json`.
Verify before claiming a capability exists — a missing install is a finding, not a detail.

---

## The ECC loop (default operating procedure)

### Step 0 — Detect the surface

Establish what is actually available before promising anything:

```bash
claude plugin list --json 2>/dev/null | head -40     # plugin installs
ls ~/.claude/skills 2>/dev/null | wc -l              # skills present
ls ~/.claude/agents 2>/dev/null | wc -l              # agents present
node --version                                        # ECC needs >= 18
```

If ECC is absent and the user wants it, use `references/installation-and-profiles.md`
— **one** install path, previewed with `plan` before `install`.

### Step 1 — Plan

Use the `planner` / `architect` agent, or the `blueprint` skill for multi-session
work. A usable plan has: overview, affected files with paths, phased steps with
dependencies and risk, testing strategy, and success criteria.

Refuse to proceed on a plan that has no testing strategy or no file paths.

### Step 2 — Establish the test contract (RED)

Load `tdd-workflow`. Write the failing test, **run it**, and show the real failure
output. Valid RED means the test compiles, executes, and fails for the intended bug
— not because of a syntax error, missing dependency, or broken fixture.

Resolve the runner once (npm / pnpm / yarn / bun) instead of assuming `npm test`;
`bun test` and `bun run test` are different commands.

### Step 3 — Implement (GREEN)

Smallest change that turns the test green. No opportunistic refactors inside the
same step. Commit at meaningful boundaries (`test:` then `fix:`/`feat:`), keeping
each commit verifiable on its own.

### Step 4 — Review from a cold start

Delegate to a read-only reviewer (`code-reviewer`, `<lang>-reviewer`) with only:
the diff/paths, the intent, and the constraints. Reviewers report; they do not
patch. Add `security-reviewer` when the change touches input, auth, payments,
file writes, or external calls — and `silent-failure-hunter` when error paths matter.

### Step 5 — Verify with a gate

Load `verification-loop`: build → typecheck → lint → tests with coverage →
security grep → diff review → PASS/FAIL report. Fix-and-repeat until PASS.

Do not report completion from a subset of the gate. Partial verification is how
"done" becomes "broken in production".

### Step 6 — Remember

`/learn-eval` for deliberate extraction; `continuous-learning-v2` captures
instincts automatically via hooks. Promote project-scoped instincts to global only
when the same pattern shows up in 2+ projects.

### Step 7 — Improve the system

If a workflow repeated, convert it: `skill-scout` (don't duplicate) →
`skill-create` → validate with `references/skill-authoring-contract.md`.
If the requirement is "never do X", it belongs in a hook or rule, not a skill.

---

## Routing table — pick the specialist, not the buzzword

| Situation | Route to |
|---|---|
| Fuzzy feature, multi-file scope | `planner`, `architect`, `code-architect`, `/plan` |
| Unfamiliar codebase | `codebase-onboarding`, `code-explorer`, `code-tour` |
| Write code test-first | `tdd-workflow` + `tdd-guide` |
| Build / type / test failure | `<lang>-build-resolver`, `/build-fix` |
| Code written, needs review | `code-reviewer`, `<lang>-reviewer`, `/code-review`, `/review-pr` |
| Security-sensitive diff | `security-reviewer`, `security-review`, `/security-scan` |
| Dead code / complexity | `refactor-cleaner`, `code-simplifier`, `/refactor-clean` |
| Browser flow verification | `e2e-runner`, `browser-qa`, `e2e-testing` |
| Context / cost pressure | `strategic-compact`, `context-budget`, `token-budget-advisor` |
| Agent system design or audit | `agentic-os`, `agent-architecture-audit`, `agent-harness-construction` |
| Eval before/after a change | `eval-harness`, `agent-eval`, `benchmark` |
| Setup / trim / repair install | `configure-ecc`, `agent-sort`, `workspace-surface-audit`, `config-gc` |
| AP a repeated workflow into a skill | `skill-scout` → `skill-create` → `skill-stocktake` |

Full inventories: `references/agents.md`, `references/skill-catalog.md`,
`references/commands.md`. Open a reference only when the routing table is
ambiguous — this is the progressive-disclosure contract.

---

## Delegation that actually works

A subagent starts with a fresh window and only what you give it. Send:

```text
GOAL      one sentence, the deliverable
SCOPE     exact paths / diff / PR number
CONSTRAINTS   conventions to honour, things not to change
EVIDENCE  test or command output the agent must produce
RETURN    the report shape you want back (findings, severity, file:line)
```

Anti-patterns: pasting the whole conversation; asking a read-only reviewer to fix
code; spawning five agents on the same file; using an Opus-tier agent for a
mechanical scan.

Model tiering: `sonnet` for most work, `opus` for architecture/reasoning-heavy
review, `haiku` for mechanical sweeps and subagents.

---

## Gates you must not bypass

- **GateGuard** denies the first write/edit of each file until you have looked at
  it; sensitive paths always gate. Satisfy it by reading/searching the target,
  never by disabling the hook or rewriting a linter config.
- **Hook profiles**: `off | minimal | standard | strict`. Lower it for a
  low-context setup, not to escape a failing check.
- **Plugin manifest**: never add `hooks` or `agents` to `.claude-plugin/plugin.json`;
  keep `"mcpServers": {}`. Both are auto-discovered and duplicate declarations
  break installs.
- **Duplicated hooks**: never paste `hooks/hooks.json` into `settings.json` after a
  plugin install — they will fire twice.

Details and env controls: `references/hooks-and-safety.md`.

---

## Quality bar for anything you ship with ECC

- [ ] A plan exists and names files and phases.
- [ ] A test failed first, and you saw it fail.
- [ ] A fresh-context review ran, and blocking findings were fixed.
- [ ] The full verification gate is PASS, not partially run.
- [ ] No secrets, no absolute personal paths, no weakened configs.
- [ ] Diff contains only what the task required.
- [ ] What was learned is captured as memory/instinct/skill, not lost in chat.

If any box is unchecked, the task is not done — say so plainly rather than
redefining "done".

---

## Anti-Patterns

**Ceremony without gates.** Announcing "TDD" and then writing tests after the
implementation. The RED step is the entire value; without it you have renamed
"test later" as "test-first".

**Review by the author.** Asking the same context to review its own diff. It will
confirm its assumptions. Delegate, or at minimum start a fresh session with only
the diff.

**Verification theatre.** Running `npm test` alone and calling it verified, when
build, typecheck and lint were never run.

**Skill sprawl.** Installing all 314 skills and 122 rule files into a 200k window,
then wondering why instructions get dropped. Select by stack (`agent-sort`), keep
MCP servers under 10.

**Hook roulette.** Disabling a hook because it blocked you, instead of reading why
it blocked you. Hooks encode hard-won failure modes.

**Silent config surgery.** Editing `plugin.json`, hook commands, or linter configs
to make a symptom disappear. Config protection exists precisely to stop this.

**Transcript hoarding.** Saving entire sessions as "memory". Distilled summaries
and instincts are memory; transcripts are debt.

---

## Reference map

| File | Open when |
|---|---|
| `references/agents.md` | You need to pick a subagent, or check its model/tools |
| `references/skill-catalog.md` | You need the right skill for a domain (all 314, grouped) |
| `references/commands.md` | You want the fastest slash entry point |
| `references/workflow-playbooks.md` | You are running a full job: feature, bug, takeover, trim, security, parallel, agent build, skill build |
| `references/hooks-and-safety.md` | A hook blocked you, or you need env/profile controls |
| `references/installation-and-profiles.md` | Install, reinstall, repair, or troubleshoot ECC |
| `references/skill-authoring-contract.md` | You are writing or validating a new skill |
| `references/repo-analysis.md` | You need the verified census, test results, and risk register behind this skill |

Load one reference at a time, only when its trigger fires. Reading all seven up
front defeats the context economics this skill is supposed to protect.

## Self-check script

```bash
python3 scripts/validate_skill.py <skill-dir> --strict
```

Validates frontmatter rules that break installs (name/directory match, inline
description, size ceilings), reference integrity, and secret patterns.

---

## Related Skills

- `tdd-workflow` — the RED/GREEN/REFACTOR engine this skill calls
- `verification-loop` — the six-phase gate
- `strategic-compact`, `context-budget` — context economics
- `continuous-learning-v2`, `unified-memory` — persistence layer
- `configure-ecc`, `agent-sort` — install and trimming
- `skill-create`, `skill-stocktake` — growing and pruning the skill library

---

*Derived from a full read of `affaan-m/ECC` v2.2.3 (commit `d2ef268`, 4,701 files,
71 agents / 314 skills / 98 commands / 122 rules / 59 hook scripts). Counts in this
skill were generated from the repository, not estimated.*
