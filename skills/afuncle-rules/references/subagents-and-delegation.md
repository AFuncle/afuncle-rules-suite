# Subagents and delegation

Use isolated subagents to parallelize independent work and to keep the main context clean. This is an optimization, not a requirement: only delegate when it removes real bottlenecks, and fall back honestly when the platform has no subagent support.

## 1. When to delegate

Delegate to a subagent when a unit of work is:

- independent of other in-flight units (no shared mutable state);
- large or noisy (broad code search, log triage, dependency audit) and would otherwise flood the main context;
- a fresh-eyes task (independent review, second opinion) that benefits from no prior bias;
- naturally parallel (several unrelated files/modules that can proceed at once).

Do NOT delegate when units share state, must run in strict order, or when coordination cost exceeds the benefit. A single local change does not need a subagent.

## 2. Platform routing

- **Claude Code**: prefer the Task/subagent tool; use read-only explore agents for research and separate agents per independent implementation unit. Use git worktrees for parallel branches when changes must stay isolated.
- **Codex and other agents**: subagent orchestration may be unavailable. Run the same gates sequentially in one context, or use `git worktree` manually. State explicitly that work ran sequentially; do not claim parallel execution that did not happen.

## 3. Context hygiene

Give each subagent only what it needs:

- its single task and the precise outcome contract for that task;
- the minimal relevant files, symbols, and constraints;
- NOT the full conversation history.

The coordinator keeps the plan, integrates results, and re-verifies at the integration point — subagent success on an isolated task is not proof that the integrated whole works.

## 4. Two-stage review per unit

For each completed unit (whether by a subagent or sequentially), review in two stages before accepting it:

1. **Spec compliance** — does it meet that unit's outcome contract and non-goals? (see `code-review.md` Round 1)
2. **Code quality** — root cause, complexity, security, tests. (see `code-review.md` Round 2)

A unit that fails stage 1 does not advance to stage 2.

## 5. Integration verification

After merging units:

- re-run the affected tests and a build/typecheck across the integrated surface;
- check for cross-unit conflicts, duplicated logic, and interface drift;
- confirm the original outcome contract holds end to end with fresh evidence.

## 6. Honesty

Never claim a subagent or worktree was used if it was not. If delegation was unavailable, say so, run the equivalent gates in the main context, and report what was and was not parallelized.
