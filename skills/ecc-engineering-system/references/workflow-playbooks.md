# ECC workflow playbooks

Field-tested sequences for the eight jobs ECC users actually run. Each playbook
names the agent, the skill, the command, and the **verification gate** — the thing
that proves the step worked instead of feeling like it did.

Golden path ECC is built around:

```text
plan → test → implement → review → verify → remember → improve
```

---

## A. Feature, start to merged PR (the default playbook)

1. **Frame it.** `/plan` (or `blueprint` skill for multi-session work). Get phases
   with file paths, dependencies, and risks. Do not accept a plan without a
   testing strategy.
2. **Lock the contract.** `planner` agent if scope is fuzzy; `architect` for
   cross-cutting design. Write the interface/type/schema first.
3. **RED.** `tdd-workflow` skill (or `/tdd`-equivalent via the skill). Write the
   failing test, **run it, show the failure**. A test that never executed is not
   RED — it is a decoration.
4. **GREEN.** Smallest change that passes. No drive-by refactors.
5. **Review from fresh context.** `code-reviewer` agent (read-only). Then
   `security-reviewer` if the change touches input, auth, payments, files, or
   external calls.
6. **Verify.** `verification-loop` skill — build, typecheck, lint, tests with
   coverage, security grep, diff review → PASS/FAIL report.
7. **Remember.** `/learn-eval` to extract what was non-obvious, or let
   `continuous-learning-v2` capture instincts automatically.
8. **Ship.** `/pr` (discovers template, analyses changes) — never `git push
   --force` on a shared branch.

**Gate:** steps 3, 6 and the reviewer's blocking findings are non-negotiable.

---

## B. Fix a bug without breaking behaviour

```text
1. Reproduce as a failing regression test  (exact bug, exact input)
2. Confirm the test fails for the right reason
3. Fix minimally; keep the test
4. Run the full affected suite + verification-loop
5. Review diff for silent failures (silent-failure-hunter agent)
```

Refuse the shortcut of "fix first, test later" — the regression test is the only
artifact that stops the bug returning. If the bug cannot be reproduced, that is
the finding, not a green light to guess.

---

## C. Take over an unfamiliar codebase

1. `codebase-onboarding` skill → architecture map, entry points, conventions,
   starter `CLAUDE.md`.
2. `code-explorer` agent on the one feature you must change: trace the execution
   path, list dependencies, name the layers.
3. `code-tour` skill if a human needs the walkthrough (`.tour` files anchored to
   real lines).
4. `workspace-surface-audit` skill → what this machine/repo can actually do now
   (MCPs, plugins, env), and what is missing.
5. `agent-sort` skill → DAILY vs LIBRARY surface for *this* repo, with evidence.

**Gate:** you can state the request path end-to-end and name the files that must
change before you edit anything.

---

## D. Trim an over-contexted setup

Symptoms: slow responses, dropped instructions, surprise cost.

1. `/context-budget` — measure before tuning.
2. Disable unused MCP servers with `/mcp` (keep < 10; tool descriptions eat the
   window, potentially down to ~70k of 200k).
3. `agent-sort` → keep only stack-matching rules/skills DAILY; move the rest to a
   searchable LIBRARY (not deletion).
4. `config-gc` skill → garbage-collect stale `~/.claude` config.
5. `strategic-compact` skill → compact at phase boundaries, not at 95%.

**Gate:** a fresh session loads the repo's stack, not the world's.

---

## E. Security pass on a sensitive feature

1. `security-review` skill as the checklist (authn/authz, input validation,
   secrets, rate limits, error leakage).
2. `security-reviewer` agent on the diff (proactive, fresh context).
3. `/security-scan` (AgentShield) for config/hook/MCP/permission/secret posture.
4. `agent-security-hardening` when the feature *is* an agent (untrusted content,
   tool abuse, workspace writes).
5. `silent-failure-hunter` for swallowed errors that hide exploitation.

**Gate:** every finding is either fixed or explicitly accepted with a reason.

---

## F. Parallel work without merge pain

1. One **git worktree per task**, not one branch per task in one directory.
2. `dmux-workflows` / `parallel-execution-optimizer` skill for the fan-out shape.
3. `team-agent-orchestration` if multiple agents own different work items; keep an
   owner + scope per item so two agents never edit the same file.
4. Merge smallest-first; re-run `verification-loop` after each merge, not once at
   the end.

**Cost warning:** each parallel context window bills independently. Parallelism
pays for independent modules, not for the same file.

---

## G. Build a persistent agent system (ECC's own meta-playbook)

1. `agentic-os` — kernel architecture, specialist agents, file-based memory,
   scheduled ops.
2. `agent-harness-construction` — action space, tool definitions, observation
   formatting for higher completion rates.
3. `agent-architecture-audit` — 12-layer audit for wrapper regression, memory
   pollution, tool-discipline failures.
4. `eval-harness` + `agent-eval` — pass@k / pass^k, cost and consistency, before
   and after every change.
5. `continuous-learning-v2` + `unified-memory` — instincts scoped per project, and
   a durable, inspectable vault shared across harnesses.

**Gate:** you cannot claim an agent improved without a before/after eval number.

---

## H. Turn a repeated workflow into a skill

1. `skill-scout` — search local, marketplace, GitHub and web first. Do not
   duplicate an existing skill.
2. `skill-create` (or `/skill-create`) — mine git history / session evidence for
   real conventions. Trigger-first description, `Use when ...`.
3. Keep `SKILL.md` focused: When to Activate, Core Concepts, examples,
   Anti-Patterns, Best Practices, Related Skills. Under 500 lines (800 hard max).
4. Validate: `node scripts/ci/validate-skills.js` and, if it will be copied to
   Codex/Cursor, `node scripts/ci/validate-skill-host-compat.js`.
5. `skill-stocktake` — periodic audit that installed skills still earn their
   context cost.

**Gate:** the skill works when invoked cold, by another person, with no verbal
context from you.
