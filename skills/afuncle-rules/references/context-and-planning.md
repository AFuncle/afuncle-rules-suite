# Context and planning

## A. Repository baseline

Gather first, do not modify:

- the current directory and the applicable project rules;
- `git status --short`;
- `git diff` for the target area;
- recent relevant commits;
- manifests, lockfiles, build and test entry points;
- reproducible evidence of the current failure or current state.

If the workspace has user changes:

- do not reset, checkout, stash, or overwrite;
- distinguish user edits from your edits;
- request a decision only when the same line has a conflict that cannot be merged safely.

## B. CodeGraph first, context-tool fallback

Prefer CodeGraph to build:

```text
entry point → callers → core logic → data/state changes → external side effects → error paths → tests
```

Also confirm:

- types and schemas;
- public interfaces;
- permission boundaries;
- persistence and transactions;
- relevant UI states;
- a working implementation of the same kind.

When CodeGraph is unavailable, use in order:

1. file tree and manifests;
2. exact text/symbol search;
3. the language server's definition/references;
4. tests and call examples;
5. Git blame/log/diff;
6. temporary diagnostic logs when needed.

Do not turn "tool unavailable" into a reason to skip context.

## C. Working example first

Before introducing a new pattern, find the closest working example in the same repo and understand it fully:

- its inputs and outputs;
- error handling;
- dependencies;
- tests;
- differences from the target scenario.

Reusing the project's pattern beats inventing a new architecture from memory.

## D. Impact map

In the plan, mark:

- must change;
- may be affected;
- explicitly not changing;
- needs verification but no change.

HIGH-RISK tasks additionally mark data, permissions, external services, and rollback points.

## E. Plan quality

A good plan includes:

- the exact file/symbol for each step;
- the expected behavior change;
- the test or observation point;
- upstream/downstream dependencies;
- the done criteria.

Task boundaries should let a reviewer independently approve or reject each step. Setup, scaffolding, and docs should fold into the deliverable they serve; do not manufacture meaningless small steps.

## F. Isolate work

For broad, experimental, or high-risk work, prefer a separate branch or worktree when the project supports it and it will not interrupt the user's flow. Verify the baseline tests before starting, so existing failures are not misattributed to the new change.

Do not commit, push, merge, or modify the main branch on your own unless the user explicitly asks.
