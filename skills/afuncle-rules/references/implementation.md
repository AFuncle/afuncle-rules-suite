# Implementation discipline

## 1. Minimal behavior increment

Implement one observable behavior at a time. Verify that behavior before moving on.

Avoid mixing these into one change:

- new feature;
- unrelated refactor;
- formatting;
- dependency upgrade;
- large renames;
- performance optimization.

Combine them only when they are required to complete the goal.

## 2. Red-Green-Refactor

For new business behavior, bugs, regression-risk logic, and refactors:

1. **RED**: write the smallest test or reproduction script; run it and confirm it fails for the expected missing/incorrect reason.
2. **GREEN**: write the least implementation that makes it pass.
3. **REFACTOR**: only after green, clean up naming, duplication, and boundaries while keeping tests green.

If the test passes first, it does not prove new behavior; fix the test or confirm the behavior already exists.

Reasonable exceptions: generated code, pure config, one-off exploration, and hard-to-automate purely visual tweaks. Exceptions must give a concrete alternative verification, not just "tested manually."

## 3. The correct order of DRY / KISS / SOLID / YAGNI

1. correct first;
2. then simple;
3. then remove duplication that belongs to the same concept;
4. then check boundaries and dependencies;
5. do not build for an imagined future.

Two similar pieces of code do not automatically mean you should abstract. Abstract only when they represent the same business concept and have the same reason to change.

## 4. Dependency gate

Before adding a third-party dependency, check:

- whether the project already has an equivalent capability;
- whether the standard library or a small amount of code can solve it clearly;
- the current locked version and compatibility;
- active maintenance, license, security record;
- bundle, startup, runtime, and API cost;
- replacement and removal cost.

When you cannot confirm an API, check the official docs, type definitions, or source of the project's locked version; do not guess from memory.

## 5. Interface and data compatibility

Do not break by default:

- public function signatures;
- API request/response;
- persistence schema;
- permission semantics;
- user workflows;
- log and error contracts.

When a change is needed, make the version, migration, compatibility window, and rollback explicit.

## 6. Observability

For external integrations, async tasks, and complex data flow, ensure failures can be located:

- errors carry useful context but do not leak secrets;
- component boundaries can observe input/output or state;
- retries have a limit and condition;
- do not swallow exceptions;
- do not use arbitrary sleeps to mask races.

Temporary diagnostic logs must be removed after the work, or converted into proper logs that follow project conventions.

## 7. Size review

When a threshold is exceeded, first ask "how many reasons to change exist," then decide whether to split. Split by business responsibility, interface, and test boundary, not by averaging lines across files.

Generated, snapshot, static data, and type declarations may be exceptions, but identify them as exceptions.
