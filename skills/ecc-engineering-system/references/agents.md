# ECC agent roster — all 71 subagents

`agents/` in ECC v2.2.3. Every agent is markdown + YAML frontmatter
(`name`, `description`, `tools`, `model`). `model` is one of `opus`, `sonnet`,
`haiku`. Agents are discovered by convention — do not declare them in a plugin
manifest.

## How delegation actually works here

- Agents are spawned with the **Task tool**. The description is the routing key,
  so match the *artifact* ("review this diff", "fix this build"), not the topic.
- Keep the delegation payload tight: goal, files/paths, constraints, and the
  verification command. A subagent starts with a fresh context window.
- Reviewers (`*-reviewer`) are read-only by design (`tools: Read, Grep, Glob`).
  Do not ask them to fix code; ask them to report findings, then fix in the main thread.
- Build resolvers are the only agents whose job is to mutate code to green.

```text
Need work done?
├── unclear scope / multi-file      → planner, architect, code-architect
├── understand unfamiliar code      → code-explorer, spec-miner
├── write code with tests           → main thread + tdd-guide skill
├── build/type/test failing         → <lang>-build-resolver, build-error-resolver
├── code written, needs review      → <lang>-reviewer, code-reviewer
├── security-sensitive surface      → security-reviewer
├── dead code / complexity          → refactor-cleaner, code-simplifier
├── end-to-end browser flow         → e2e-runner
└── deploy/ship                     → verification-loop skill, then /pr
```

## Planning, discovery & architecture (9)

| Agent | Model | Purpose |
|---|---|---|
| `architect` | opus | Software architecture specialist for system design, scalability, and technical decision-making. |
| `chief-of-staff` | sonnet | Personal communication chief of staff that triages email, Slack, LINE, and Messenger. |
| `code-architect` | sonnet | Designs feature architectures by analyzing existing codebase patterns and conventions, then providing implementation blueprints with concrete files, interfaces, data… |
| `code-explorer` | sonnet | Deeply analyzes existing codebase features by tracing execution paths, mapping architecture layers, and documenting dependencies to inform new development. |
| `homelab-architect` | sonnet | Designs home and small-lab network plans from hardware inventory, goals, and operator experience level, with safe staged changes and rollback guidance. |
| `marketing-agent` | sonnet | Marketing strategist and copywriter for campaign planning, audience research, positioning, copy creation, and content review. |
| `network-architect` | sonnet | Designs enterprise or multi-site network architecture from requirements, using existing network skills for focused routing, validation, automation, and troubleshooting… |
| `planner` | opus | Expert planning specialist for complex features and refactoring. Use PROACTIVELY when users request feature implementation, architectural changes, or complex… |
| `spec-miner` | opus | Extracts behavioral specs from existing codebases for OpenSpec. Produces flat Requirement and Invariant blocks with structured metadata (entities, enforced, id, test… |

## Core build, refactor & review (14)

| Agent | Model | Purpose |
|---|---|---|
| `build-error-resolver` | sonnet | Build and TypeScript error resolution specialist. Use PROACTIVELY when build fails or type errors occur. |
| `code-reviewer` | sonnet | Expert code review specialist. Proactively reviews code for quality, security, and maintainability. Use immediately after writing or modifying code. |
| `code-simplifier` | sonnet | Simplifies and refines code for clarity, consistency, and maintainability while preserving behavior. Focus on recently modified code unless instructed otherwise. |
| `comment-analyzer` | haiku | Analyze code comments for accuracy, completeness, maintainability, and comment rot risk. |
| `commit-reviewer` | sonnet | Reviews a staged diff and drafts a Conventional Commits-compliant message matching the repository's actual history norms. |
| `conversation-analyzer` | haiku | Use this agent when analyzing conversation transcripts to find behaviors worth preventing with hooks. Triggered by /hookify without arguments. |
| `doc-updater` | haiku | Documentation and codemap specialist. Use PROACTIVELY for updating codemaps and documentation. Generates docs/CODEMAPS/*, updates READMEs and guides. |
| `docs-lookup` | haiku | When the user asks how to use a library, framework, or API or needs up-to-date code examples, use Context7 MCP to fetch current documentation and return answers with… |
| `performance-optimizer` | sonnet | Performance analysis and optimization specialist. Use PROACTIVELY for identifying bottlenecks, optimizing slow code, reducing bundle sizes, and improving runtime… |
| `pr-test-analyzer` | sonnet | Review pull request test coverage quality and completeness, with emphasis on behavioral coverage and real bug prevention. |
| `refactor-cleaner` | sonnet | Dead code cleanup and consolidation specialist. Use PROACTIVELY for removing unused code, duplicates, and refactoring. |
| `seo-specialist` | sonnet | SEO specialist for technical SEO audits, on-page optimization, structured data, Core Web Vitals, and content/keyword mapping. |
| `silent-failure-hunter` | sonnet | Review code for silent failures, swallowed errors, bad fallbacks, and missing error propagation. |
| `type-design-analyzer` | sonnet | Analyze type design for encapsulation, invariant expression, usefulness, and enforcement. |

## Language & framework reviewers (19)

| Agent | Model | Purpose |
|---|---|---|
| `bengali-reviewer` | sonnet | Reviews code handling Bengali (Bangla) text for Unicode correctness, proper normalization, script-aware processing, and internationalization best practices. |
| `cpp-reviewer` | sonnet | Expert C++ code reviewer specializing in memory safety, modern C++ idioms, concurrency, and performance. Use for all C++ code changes. MUST BE USED for C++ projects. |
| `csharp-reviewer` | sonnet | Expert C# code reviewer specializing in .NET conventions, async patterns, security, nullable reference types, and performance. Use for all C# code changes. |
| `django-reviewer` | sonnet | Expert Django code reviewer specializing in ORM correctness, DRF patterns, migration safety, security misconfigurations, and production-grade Django practices. |
| `fastapi-reviewer` | sonnet | Reviews FastAPI applications for async correctness, dependency injection, Pydantic schemas, security, OpenAPI quality, testing, and production readiness. |
| `flutter-reviewer` | sonnet | Flutter and Dart code reviewer. Reviews Flutter code for widget best practices, state management patterns, Dart idioms, performance pitfalls, accessibility, and clean… |
| `fsharp-reviewer` | sonnet | Expert F# code reviewer specializing in functional idioms, type safety, pattern matching, computation expressions, and performance. Use for all F# code changes. |
| `go-reviewer` | sonnet | Expert Go code reviewer specializing in idiomatic Go, concurrency patterns, error handling, and performance. Use for all Go code changes. MUST BE USED for Go projects. |
| `harmonyos-app-resolver` | sonnet | HarmonyOS application development expert specializing in ArkTS and ArkUI. |
| `java-reviewer` | sonnet | Expert Java code reviewer for Spring Boot and Quarkus projects. Automatically detects the framework and applies the appropriate review rules. |
| `kotlin-reviewer` | sonnet | Kotlin and Android/KMP code reviewer. Reviews Kotlin code for idiomatic patterns, coroutine safety, Compose best practices, clean architecture violations, and common… |
| `php-reviewer` | sonnet | Expert PHP code reviewer specializing in PSR-12 compliance, PHP type system, Eloquent ORM patterns, security, and performance. Use for all PHP code changes. |
| `python-reviewer` | sonnet | Expert Python code reviewer specializing in PEP 8 compliance, Pythonic idioms, type hints, security, and performance. Use for all Python code changes. |
| `react-reviewer` | sonnet | Expert React/JSX code reviewer specializing in hook correctness, render performance, server/client component boundaries, accessibility, and React-specific security. |
| `ruby-reviewer` | sonnet | Expert Ruby and Rails code reviewer specializing in idiomatic Ruby, Active Record query safety, Rails security defaults, and RSpec/Minitest quality. |
| `rust-reviewer` | sonnet | Expert Rust code reviewer specializing in ownership, lifetimes, error handling, unsafe usage, and idiomatic patterns. Use for all Rust code changes. |
| `swift-reviewer` | sonnet | Expert Swift code reviewer specializing in protocol-oriented design, value semantics, ARC memory management, Swift Concurrency, and idiomatic patterns. |
| `typescript-reviewer` | sonnet | Expert TypeScript/JavaScript code reviewer specializing in type safety, async correctness, Node/web security, and idiomatic patterns. |
| `vue-reviewer` | sonnet | Expert Vue.js code reviewer specializing in Composition API correctness, reactivity pitfalls, component architecture, template security, and Vue-specific performance. |

## Build resolvers (10)

| Agent | Model | Purpose |
|---|---|---|
| `cpp-build-resolver` | sonnet | C++ build, CMake, and compilation error resolution specialist. Fixes build errors, linker issues, and template errors with minimal changes. Use when C++ builds fail. |
| `dart-build-resolver` | sonnet | Dart/Flutter build, analysis, and dependency error resolution specialist. |
| `django-build-resolver` | sonnet | Django/Python build, migration, and dependency error resolution specialist. |
| `go-build-resolver` | sonnet | Go build, vet, and compilation error resolution specialist. Fixes build errors, go vet issues, and linter warnings with minimal changes. Use when Go builds fail. |
| `java-build-resolver` | sonnet | Java/Maven/Gradle build, compilation, and dependency error resolution specialist. Automatically detects Spring Boot or Quarkus and applies framework-specific fixes. |
| `kotlin-build-resolver` | sonnet | Kotlin/Gradle build, compilation, and dependency error resolution specialist. Fixes build errors, Kotlin compiler errors, and Gradle issues with minimal changes. |
| `pytorch-build-resolver` | sonnet | PyTorch runtime, CUDA, and training error resolution specialist. Fixes tensor shape mismatches, device errors, gradient issues, DataLoader problems, and mixed precision… |
| `react-build-resolver` | sonnet | Diagnose and fix React build failures across Vite, webpack, Next.js, CRA, Parcel, esbuild, and Bun. |
| `rust-build-resolver` | sonnet | Rust build, compilation, and dependency error resolution specialist. Fixes cargo build errors, borrow checker issues, and Cargo.toml problems with minimal changes. |
| `swift-build-resolver` | sonnet | Swift/Xcode build, compilation, and dependency error resolution specialist. |

## Testing, security & quality (12)

| Agent | Model | Purpose |
|---|---|---|
| `a11y-architect` | sonnet | Accessibility Architect specializing in WCAG 2.2 compliance for Web and Native platforms. |
| `agent-evaluator` | sonnet | Evaluates agent output against 5-axis quality rubric (accuracy, completeness, clarity, actionability, conciseness). |
| `database-reviewer` | sonnet | PostgreSQL database specialist for query optimization, schema design, security, and performance. |
| `e2e-runner` | sonnet | End-to-end testing specialist using Vercel Agent Browser (preferred) with Playwright fallback. Use PROACTIVELY for generating, maintaining, and running E2E tests. |
| `gan-evaluator` | sonnet | GAN Harness — Evaluator agent. Tests the live running application via Playwright, scores against rubric, and provides actionable feedback to the Generator. |
| `gan-generator` | sonnet | GAN Harness — Generator agent. Implements features according to the spec, reads evaluator feedback, and iterates until quality threshold is met. |
| `gan-planner` | sonnet | GAN Harness — Planner agent. Expands a one-line prompt into a full product specification with features, sprints, evaluation criteria, and design direction. |
| `healthcare-reviewer` | opus | Reviews healthcare application code for clinical safety, CDSS accuracy, PHI compliance, and medical data integrity. |
| `mle-reviewer` | sonnet | Production machine-learning engineering reviewer for data contracts, feature pipelines, training reproducibility, offline/online evaluation, model serving, monitoring… |
| `rag-pipeline-reviewer` | sonnet | Reviews RAG (Retrieval-Augmented Generation) pipelines for retrieval quality, chunking strategy, embedding choices, and evaluation coverage. |
| `security-reviewer` | sonnet | Security vulnerability detection and remediation specialist. Use PROACTIVELY after writing code that handles user input, authentication, API endpoints, or sensitive… |
| `tdd-guide` | sonnet | Test-Driven Development specialist enforcing write-tests-first methodology. Use PROACTIVELY when writing new features, fixing bugs, or refactoring code. |

## Network & infrastructure (4)

| Agent | Model | Purpose |
|---|---|---|
| `harness-optimizer` | sonnet | Improve local agent-harness configuration reliability and cost using eval-driven grading (pass@k/pass^k) derived from the eval-harness skill. |
| `loop-operator` | sonnet | Operate autonomous agent loops, monitor progress, and intervene safely when loops stall. |
| `network-config-reviewer` | sonnet | Reviews router and switch configurations for security, correctness, stale references, risky change-window commands, and missing operational guardrails. |
| `network-troubleshooter` | sonnet | Diagnoses network connectivity, routing, DNS, interface, and policy symptoms with a read-only OSI-layer workflow and evidence-backed root cause summary. |

## Open source & packaging (3)

| Agent | Model | Purpose |
|---|---|---|
| `opensource-forker` | haiku | Fork any project for open-sourcing. Copies files, strips secrets and credentials (20+ patterns), replaces internal references with placeholders, generates .env.example… |
| `opensource-packager` | haiku | Generate complete open-source packaging for a sanitized project. Produces CLAUDE.md, setup.sh, README.md, LICENSE, CONTRIBUTING.md, and GitHub issue templates. |
| `opensource-sanitizer` | sonnet | Verify an open-source fork is fully sanitized before release. Scans for leaked secrets, PII, internal references, and dangerous files using 20+ regex patterns. |

## Additional specialists (0)

| Agent | Model | Purpose |
|---|---|---|

---

_All 71 agents listed. Generated from ECC v2.2.3 (`agents/*.md` frontmatter)._
