# Task modes

Pick the lightest mode that is still safe. Process depth is set by impact surface, not by the length of the task description.

## QUICK

Fits:

- copy, comments, spelling;
- a single local style tweak;
- obvious and reversible small adjustments;
- no change to public behavior, data, permissions, interfaces, or dependencies.

Still required:

1. read the target file and nearby conventions;
2. check the workspace state;
3. make the smallest change;
4. run the narrowest effective verification;
5. report the result briefly.

Do not output a long strategy report.

## STANDARD

Fits:

- new feature or behavior change;
- bug fix;
- multi-file change;
- refactor;
- API or data-flow change;
- new third-party integration;
- frontend change with moderate regression risk.

Requires: outcome contract, a lightweight strategy gate, a context map, a concrete plan, test evidence, and a diff review.

## HIGH-RISK

Entered if any of these match:

- authentication, authorization, privilege escalation;
- payment, billing, orders, or money;
- PII, privacy, secrets, tokens;
- file/record deletion, bulk writes;
- database schema or data migrations;
- breaking changes to public APIs;
- production config, deploy, traffic switching;
- security boundaries, encryption, signing;
- large-scale performance/cost impact;
- irreversible or hard-to-roll-back operations.

Extra requirements:

- a risk list and affected parties;
- a rollback and recovery plan;
- a compatibility and migration strategy;
- monitoring/audit signals;
- explicit confirmation before any irreversible action.

## Escalation rules

Raise the mode by at least one level when:

- you cannot determine the impact range;
- there are no relevant tests;
- the code is highly coupled;
- the user's existing changes overlap the target area;
- a new dependency or external service is involved;
- there is a production issue but no real logs;
- more than three modules need coordinated changes.

## Confirmation boundary

Do not repeatedly wait for confirmation on low-risk details. Ask one key question only when different interpretations would significantly change architecture, data, user behavior, budget, or risk.

In HIGH-RISK, investigation, planning, tests, reversible code, and migration drafts may be done first; the actual migration, deploy, deletion, credential rotation, and other external side effects must be confirmed first.
