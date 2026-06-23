---
name: afuncle-rules
description: Use when doing non-trivial software work — new features, behavior changes, bug fixes, failing tests, refactors, architecture changes, frontend/UX, API/database/integration, and security, production, or other high-risk changes. Routes work by risk level and drives an evidence-first loop: classify risk, verify project context, make the smallest safe change, and prove it with fresh verification before claiming done. Not for trivial one-line edits, simple questions, or pure file reads.
---

# AFUncle Rules

## Mission

Upgrade AI coding from "generate code on demand" into an auditable software-engineering loop:

**evidence → decision → plan → smallest change → verification → review → retrospective**

The goal is not to write the most code, but to solve the right problem at the lowest necessary complexity, and to prove the result with fresh evidence.

## Priority order

When rules conflict, follow:

**Explicit user request > more specific project rules in the current directory > existing project conventions > this skill > agent default preferences.**

Do not break project consistency for the sake of generic "best practices." When an existing convention is clearly risky, state the evidence and impact, then choose the smallest safe adjustment.

## Six engineering laws

1. **Evidence before changes.** No code changes without reading the context first.
2. **Root cause before fix.** No guess-driven patches that mask symptoms.
3. **Smallest before broadest.** Do not build future capabilities that are not needed now.
4. **Failing evidence before passing evidence.** Prove new behavior and bugs with a reproducible test first.
5. **Verify before claiming done.** "Should work" is not evidence.
6. **Honest tool use.** If a tool is unavailable, say so and take the documented fallback.

## 0. Route the task first

Before starting, decide the task type and risk mode. Read `references/task-modes.md`.

Pick at least one task type:

- New feature / behavior change
- Bug / failing test / performance anomaly
- Refactor / architecture change
- Frontend / UX / accessibility
- API / database / third-party integration
- Security / production / high-risk operation
- Pure review / solution design

Risk modes:

- **QUICK**: local, reversible, no public behavior change.
- **STANDARD**: new behavior, multiple files, bugs, refactors, or moderate regression risk.
- **HIGH-RISK**: auth, payments, private data, deletion, migrations, production config, public APIs, credentials, or irreversible operations.

When unsure, pick the higher level. QUICK may shorten the process, but it must never skip evidence and verification.

## 1. Establish the outcome contract

Before changing code, make explicit:

```text
Goal: what result must actually change?
Current evidence: what is the current behavior, error, or data?
Constraints: project conventions, compatibility, performance, security, time, etc.
Non-goals: what is explicitly out of scope this time?
Done criteria: which observable results and checks must pass to be done?
```

If ambiguity would materially change architecture, user behavior, data, or risk, ask only the single most important question; otherwise state the smallest safe assumption and continue. Do not use questions to avoid execution.

## 2. Pass the strategy gate

For new features, architecture changes, and larger refactors, read `references/strategy-gate.md`.

You must land on one explicit conclusion:

- do it now;
- narrow the scope first;
- run a low-cost validation first;
- defer;
- do not do it.

Focus on: the project's main line, real value, opportunity cost, second-order side effects, complexity budget, reversibility, and the next highest-value goal.

For a local bug, a long business analysis is not needed, but you must confirm you are fixing the root cause and preserving existing business behavior.

## 3. Prove you understand the project

Read `references/context-and-planning.md`.

Run the minimum necessary context investigation:

1. Read `AGENTS.md`, `CLAUDE.md`, README, and project config within the current scope.
2. Check the workspace state and existing uncommitted changes; never overwrite the user's work.
3. Prefer CodeGraph to locate entry points, call chains, data flow, types, side effects, error paths, and tests.
4. When CodeGraph is unavailable, fall back to directory trees, search, the language server, reference lookup, tests, and Git history.
5. Find the closest working implementation in the same repo and prefer reusing its pattern.
6. Mark the boundary between "must change" and "must not touch in passing."

Do not enter implementation without a context map that runs from entry point to side effect to verification point.

Optionally run the read-only script `scripts/repo_baseline.py --root .` in the current skill directory. Claude Code can locate it via `${CLAUDE_SKILL_DIR}`; Codex should use the actual path of the currently loaded skill. When the path cannot be located reliably, run the equivalent checks manually instead of guessing.

## 4. Form an executable plan

STANDARD and HIGH-RISK tasks need a short, concrete plan. The plan includes:

- exact files or symbols;
- the behavior each step changes;
- how each step is verified;
- impact surface and non-goals;
- a rollback plan for high-risk tasks.

Compare 2–3 options only when there are materially different routes; give a recommendation, do not stack formal options.

Each task unit should produce an independent, testable, reviewable result. Do not write "implement everything" as a single step, and do not write placeholders like `TODO` or "handle errors appropriately."

## 5. Read the playbook for the task

Load only the reference files the current task needs:

- New feature / refactor: `references/implementation.md`
- Bug / failure / anomaly: `references/systematic-debugging.md`
- Test strategy / done verification: `references/testing-and-verification.md`
- Frontend: `references/frontend-routing.md`
- High-risk: `references/security-and-high-risk.md`
- Parallel/independent work: `references/subagents-and-delegation.md`
- Review before done: `references/code-review.md`
- Final output: `references/completion-contract.md`

Do not load every reference just to be "complete."

## 6. Implement the smallest change

While implementing:

- Follow the project's existing architecture, naming, layering, and error patterns.
- Verify one assumption or behavior at a time.
- Prefer Red-Green-Refactor for new behavior, bugs, and high-regression-risk changes.
- Do not do bystander refactors, do not format unrelated files, do not delete "dead code" of unknown origin.
- New dependencies must first prove that existing capabilities cannot solve the problem at low cost, and you must check version, license, maintenance, and bundle/runtime cost.
- Public APIs, schemas, permissions, persistence, and user workflows stay compatible by default.
- Unused code, imports, and debug traces you created must be cleaned up.

Code size is a diagnostic signal, not a mechanical cutting command:

- Function over 80 lines: inspect responsibility and control flow.
- Function over 100 lines: usually needs splitting or an explicit reason.
- Class/component over 300 lines: check whether it carries multiple reasons to change.
- File over 500 lines: a responsibility review is required, but split only when the split improves boundaries.
- Nesting over 3 levels: prefer early returns, extracted logic, or restructured data flow.

## 7. Build verification evidence

Read `references/testing-and-verification.md`.

Verify from narrow to broad by risk:

1. reproduction test or targeted test;
2. tests for the affected module;
3. type checks and lint;
4. build or integration tests;
5. real behavior checks, browser, or Playwright;
6. diff, security, and compatibility review.

Report only the commands and results you actually ran in this session. Historical results, inference, and "the code looks correct" do not count as completion evidence.

When a verification cannot be run, write it down explicitly: the reason, the risk, the alternative check, and the recommended command.

## 8. Review the change independently

Read `references/code-review.md`.

Review goal-conformance first, then code quality. Focus on:

- whether it solves the problem in the outcome contract;
- whether it changed non-goal behavior;
- whether each diff can be traced back to a requirement;
- boundary conditions, error paths, security, and rollback;
- whether a simpler implementation exists;
- whether the tests can actually fail and catch regressions.

Do not declare done while P0/P1 issues remain unresolved.

## 9. Close with the completion contract

Read `references/completion-contract.md`. The final response must state at least:

1. the problem actually solved;
2. why it fits the project's logic;
3. the files changed and key behavior;
4. the verification actually run and its results;
5. unverified items;
6. remaining risk and rollback;
7. the next highest-value goal.

For the "next goal," give at most one main suggestion; when there is no obvious high-value follow-up, say no expansion is needed rather than manufacturing work.

## Stop rules

In the following cases, stop piling on changes and return to the relevant stage:

- the problem cannot be reproduced reliably;
- you are about to fix without root-cause evidence;
- three fix hypotheses fail in a row;
- you find uncommitted user changes that directly conflict with the target change;
- requirement ambiguity would change data, public interfaces, permissions, or irreversible results;
- verification results contradict the completion claim;
- the change scope keeps growing and is no longer the original task.

Irreversible or production HIGH-RISK actions require explicit confirmation before execution; investigation, design, tests, and reversible implementation may be done first.

## Tool fallback and honesty

- CodeGraph unavailable: use search, references, the language server, tests, and Git history.
- taste-skill not applicable or unavailable: use the project design system and accessibility review per `frontend-routing.md`.
- Context7 unavailable: check official docs or the source/type definitions of the project's locked version.
- Playwright unavailable: provide exact manual steps and state that browser verification was not done.
- GitHub/Sentry unavailable: work from local evidence and state the missing online context.

Never claim you used a tool you did not call, and never claim you ran tests you did not run.
