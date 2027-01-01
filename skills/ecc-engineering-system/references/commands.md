# ECC command shims — all 98

`commands/` in ECC v2.2.3. These are **legacy compatibility shims**; ECC itself
says new workflow development lands in `skills/` first. They remain the fastest
keyboard entry points, so use them as triggers and let them load the matching skill.

## The 20 that matter most

| Command | Use it when |
|---|---|
| `/plan` | You want a phased implementation plan before code is written |
| `/plan-prd` | You need a lean problem-first PRD, then plan |
| `/feature-dev` | Guided feature build with codebase understanding |
| `/code-review` | Review local diff or a GitHub PR (`/code-review 123`) |
| `/review-pr` | Multi-agent PR review (code, comments, tests, silent failures) |
| `/quality-gate` | Formatter/quality gate for one file |
| `/test-coverage` | Find coverage gaps and generate missing tests |
| `/build-fix` | Build or type errors, minimal safe fixes |
| `/refactor-clean` | Dead-code removal with verification |
| `/security-scan` | AgentShield across agent/hook/MCP/secret surfaces |
| `/checkpoint` | Save verified state before a risky step |
| `/save-session` + `/resume-session` | Hand a long task to a future session |
| `/learn` + `/learn-eval` | Turn this session into reusable guidance |
| `/instinct-status` | See what continuous-learning has captured |
| `/evolve` | Cluster instincts into skills/commands/agents |
| `/model-route` | Pick a model tier by complexity, risk, budget |
| `/santa-loop` | Two independent reviewers must both approve |
| `/gan-build` | Generator/evaluator loop with bounded iterations |
| `/plan-canvas` | Annotate-and-approve a plan or HTML artifact in the browser |

`/aside` is the context-saver: ask a side question without derailing the task.

## Plan, spec, PRD & codebase orientation (10)

| Command | What it does |
|---|---|
| `/code-review` | Code review — local uncommitted changes or GitHub PR (pass PR number/URL for PR mode). |
| `/ecc-guide` | Navigate ECC's current agents, skills, commands, hooks, install profiles, and docs from the live repository surface. |
| `/feature-dev` | Guided feature development with codebase understanding and architecture focus |
| `/plan-prd` | Generate a lean, problem-first PRD and hand off to /plan for implementation planning. |
| `/plan` | Restate requirements, assess risks, and create step-by-step implementation plan. WAIT for user CONFIRM before touching any code. |
| `/project-init` | Detect a project's stack and produce a dry-run ECC onboarding plan using the repository's install manifests and stack mappings. |
| `/prp-plan` | Create comprehensive feature implementation plan with codebase analysis and pattern extraction |
| `/prp-prd` | Interactive PRD generator - problem-first, hypothesis-driven product spec with back-and-forth questioning |
| `/update-codemaps` | Scan project structure and generate token-lean architecture codemaps. |
| `/update-docs` | Sync documentation from source-of-truth files such as scripts, schemas, routes, and exports. |

## Implement, commit & ship (11)

| Command | What it does |
|---|---|
| `/aside` | Answer a quick side question without interrupting or losing context from the current task. Resume work automatically after answering. |
| `/build-fix` | Detect the project build system and incrementally fix build/type errors with minimal safe changes. |
| `/checkpoint` | Create, verify, or list workflow checkpoints after running verification checks. |
| `/pr` | Create a GitHub PR from current branch with unpushed commits — discovers templates, analyzes changes, pushes |
| `/prp-commit` | Quick commit with natural language file targeting — describe what to commit in plain English |
| `/prp-implement` | Execute an implementation plan with rigorous validation loops |
| `/prp-pr` | Alias of /pr for the PRP workflow series. Use when creating a pull request mid-PRP workflow; otherwise use /pr. |
| `/quality-gate` | Run the ECC formatter quality gate for a single file and report remediation steps. |
| `/refactor-clean` | Safely identify and remove dead code with verification after each change. |
| `/review-pr` | Comprehensive PR review using specialized agents (code-reviewer, comment-analyzer, pr-test-analyzer, silent-failure-hunter, type-design-analyzer… |
| `/test-coverage` | Analyze coverage, identify gaps, and generate missing tests toward the target threshold. |

## Session, memory & learning (18)

| Command | What it does |
|---|---|
| `/checkpoint` | Create, verify, or list workflow checkpoints after running verification checks. |
| `/cost-report` | Generate a local Claude Code cost report from the ECC cost-tracker metrics log. |
| `/evolve` | Analyze instincts and suggest or generate evolved structures |
| `/instinct-export` | Export instincts from project/global scope to a file |
| `/instinct-import` | Import instincts from file or URL into project/global scope |
| `/instinct-status` | Show learned instincts (project + global) with confidence |
| `/learn-eval` | Extract reusable patterns from the session, self-evaluate quality before saving, and determine the right save location (Global vs Project). |
| `/learn` | Extract reusable patterns from the current session and save them as candidate skills or guidance. |
| `/projects` | List known projects and their instinct statistics |
| `/promote` | Promote project-scoped instincts to global scope |
| `/prune` | Delete pending instincts older than 30 days that were never promoted. |
| `/resume-session` | Load the most recent session file from ~/.claude/session-data/ and resume work with full context from where the last session ended. |
| `/save-session` | Save current session state to a dated file in ~/.claude/session-data/ so work can be resumed in a future session with full context. |
| `/sessions` | Manage Claude Code session history, aliases, and session metadata. |
| `/skill-create` | Analyze local git history to extract coding patterns and generate SKILL.md files. Local version of the Skill Creator GitHub App. |
| `/skill-health` | Show skill portfolio health dashboard with charts and analytics. |
| `/skill-host-compat` | Lint ECC skills for Codex/Cursor-safe frontmatter and Claude-only substitutions before a skill PR. |
| `/token-card` | Render a token-usage stat card from local agent session logs and commit it to the repo. Invokes the token-card skill. |

## Hooks & automation (10)

| Command | What it does |
|---|---|
| `/auto-update` | Pull the latest ECC repo changes and reinstall the current managed targets. |
| `/harness-audit` | Run a deterministic repository harness audit and return a prioritized scorecard. |
| `/hookify-configure` | Enable or disable hookify rules interactively |
| `/hookify-help` | Get help with the hookify system |
| `/hookify-list` | List all configured hookify rules |
| `/hookify` | Create hooks to prevent unwanted behaviors from conversation analysis or explicit instructions. |
| `/model-route` | Recommend the best model tier for the current task based on complexity, risk, and budget. |
| `/pm2` | Analyze a project and generate PM2 service commands for detected frontend, backend, or database services. |
| `/security-scan` | Run AgentShield against agent, hook, MCP, permission, and secret surfaces. |
| `/setup-pm` | Configure your preferred package manager (npm/pnpm/yarn/bun) |

## Multi-model & orchestration (11)

| Command | What it does |
|---|---|
| `/gan-build` | Run a generator/evaluator build loop for implementation tasks with bounded iterations and scoring. |
| `/gan-design` | Run a generator/evaluator design loop for frontend or visual work with bounded iterations and scoring. |
| `/loop-start` | Prepare a managed autonomous loop pattern with safety defaults and explicit stop conditions, then print the commands to launch and monitor it. |
| `/loop-status` | Inspect active loop state, progress, failure signals, and recommended intervention. |
| `/multi-backend` | Run a backend-focused multi-model workflow for APIs, algorithms, data, and business logic. |
| `/multi-execute` | Execute a multi-model implementation plan while preserving Claude as the only filesystem writer. |
| `/multi-frontend` | Run a frontend-focused multi-model workflow for components, layouts, animation, and UI polish. |
| `/multi-plan` | Create a multi-model (Codex + Antigravity) implementation plan without modifying production code. |
| `/multi-workflow` | Run a full multi-model development workflow with research, planning, execution, optimization, and review. |
| `/plan-canvas` | Open a plan or HTML artifact in the browser Plan Canvas for annotate-and-approve review. |
| `/santa-loop` | Adversarial dual-review convergence loop — two independent model reviewers must both approve before code ships. |

## Orchestrated feature flows (orch-*) (6)

| Command | What it does |
|---|---|
| `/orch-add-feature` | Orchestrate building a brand-new feature end to end — research, plan, TDD, review, gated commit. Wrapper that kicks off the orch-add-feature skill. |
| `/orch-build-mvp` | Orchestrate bootstrapping a working MVP from a design/spec doc — ingest, slice, scaffold, TDD, review, gated commit (reuses the GAN harness). |
| `/orch-change-feature` | Orchestrate altering an existing, working feature to new desired behavior — update tests to the new spec, change impl, review, gated commit. |
| `/orch-fix-defect` | Orchestrate fixing a bug — reproduce it as a failing regression test, fix to green, review, gated commit. Wrapper for the orch-fix-defect skill. |
| `/orch-refine-code` | Orchestrate a behavior-preserving refactor — confirm tests green, restructure without changing behavior, keep green, review, gated commit. |
| `/orch-review` | Run the orch-review native Workflow over a diff (local changes or a GitHub PR) and report blocking vs advisory findings. |

## Epic & issue coordination (9)

| Command | What it does |
|---|---|
| `/epic-claim` | Claim an epic issue, stamp coordination state, and sync local ownership. |
| `/epic-decompose` | Break an epic into task children without creating task branches. |
| `/epic-publish` | Publish a validated epic update back to the issue and local cache. |
| `/epic-review` | Mark epic review requested, approved, or changes requested. |
| `/epic-sync` | Sync epic issue bodies, labels, and local coordination snapshots from GitHub. |
| `/epic-unblock` | Sweep blocked epic issues and reopen anything whose dependencies are closed. |
| `/epic-validate` | Validate epic readiness, dependencies, and coordination policy. |
| `/issue-review` | Review a GitHub issue the way /code-review reviews a PR — verify the report against the codebase, find duplicates and prior fixes, score… |
| `/jira` | Retrieve a Jira ticket, analyze requirements, update status, or add comments. Uses the jira-integration skill and MCP or REST API. |

## Language packs (build / review / test) (22)

| Command | What it does |
|---|---|
| `/cpp-build` | Fix C++ build errors, CMake issues, and linker problems incrementally. Invokes the cpp-build-resolver agent for minimal, surgical fixes. |
| `/cpp-review` | Comprehensive C++ code review for memory safety, modern C++ idioms, concurrency, and security. Invokes the cpp-reviewer agent. |
| `/cpp-test` | Enforce TDD workflow for C++. Write GoogleTest tests first, then implement. Verify coverage with gcov/lcov. |
| `/fastapi-review` | Review a FastAPI application for architecture, async correctness, dependency injection, Pydantic schemas, security, performance, and testability. |
| `/flutter-build` | Fix Dart analyzer errors and Flutter build failures incrementally. Invokes the dart-build-resolver agent for minimal, surgical fixes. |
| `/flutter-review` | Review Flutter/Dart code for idiomatic patterns, widget best practices, state management, performance, accessibility, and security. |
| `/flutter-test` | Run Flutter/Dart tests, report failures, and incrementally fix test issues. Covers unit, widget, golden, and integration tests. |
| `/go-build` | Fix Go build errors, go vet warnings, and linter issues incrementally. Invokes the go-build-resolver agent for minimal, surgical fixes. |
| `/go-review` | Comprehensive Go code review for idiomatic patterns, concurrency safety, error handling, and security. Invokes the go-reviewer agent. |
| `/go-test` | Enforce TDD workflow for Go. Write table-driven tests first, then implement. Verify 80%+ coverage with go test -cover. |
| `/gradle-build` | Fix Gradle build errors for Android and KMP projects |
| `/kotlin-build` | Fix Kotlin/Gradle build errors, compiler warnings, and dependency issues incrementally. |
| `/kotlin-review` | Comprehensive Kotlin code review for idiomatic patterns, null safety, coroutine safety, and security. Invokes the kotlin-reviewer agent. |
| `/kotlin-test` | Enforce TDD workflow for Kotlin. Write Kotest tests first, then implement. Verify 80%+ coverage with Kover. |
| `/python-review` | Comprehensive Python code review for PEP 8 compliance, type hints, security, and Pythonic idioms. Invokes the python-reviewer agent. |
| `/react-build` | Fix React build failures (Vite, webpack, Next.js, CRA, Parcel, esbuild, Bun) incrementally — JSX/TSX compile errors, hydration mismatches… |
| `/react-review` | Comprehensive React/JSX code review for hook correctness, render performance, server/client component boundaries, accessibility, and React-specific… |
| `/react-test` | Enforce TDD workflow for React. Write React Testing Library tests first (behavior-focused, accessibility-first), then implement components. |
| `/rust-build` | Fix Rust build errors, borrow checker issues, and dependency problems incrementally. |
| `/rust-review` | Comprehensive Rust code review for ownership, lifetimes, error handling, unsafe usage, and idiomatic patterns. Invokes the rust-reviewer agent. |
| `/rust-test` | Enforce TDD workflow for Rust. Write tests first, then implement. Verify 80%+ coverage with cargo-llvm-cov. |
| `/vue-review` | Comprehensive Vue.js code review for Composition API correctness, reactivity, composable patterns, template security, accessibility, and Vue-specific… |

## Cross-provider review & campaign (2)

| Command | What it does |
|---|---|
| `/astra-review` | Send Claude-written code to GPT-6-Astra (ChatGPT, via Codex CLI) for an independent cross-provider review, then fix what it finds. |
| `/marketing-campaign` | Plan and execute a full marketing campaign. Accepts a product brief and returns positioning, landing page copy, email sequence, social posts, ad… |

---

_All 98 commands listed. Generated from ECC v2.2.3 (`commands/*.md`). Retired short shims (`/tdd`, `/e2e`, `/eval`, `/verify`, `/orchestrate`) live in `legacy-command-shims/` and are opt-in only._
