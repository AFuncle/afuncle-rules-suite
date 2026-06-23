# Systematic debugging

Core rule: **no fix proposed without root-cause investigation.**

## Phase 1: reproduce reliably and gather evidence

1. Read the full error, warnings, stack trace, status code, and related logs.
2. Write down exact reproduction steps, inputs, environment, and expected/actual results.
3. Check recent related code, dependency, config, and environment changes.
4. When you cannot reproduce, strengthen observability first; do not guess.
5. In multi-component systems, check each boundary: data in, data out, config propagation, and state changes.
6. Trace a bad value or error state upward from the failure point to its source; fix the source, not the deepest symptom.

Output one falsifiable hypothesis:

```text
I believe the root cause is X, because evidence Y; if true, the minimal experiment Z should produce result R.
```

## Phase 2: compare patterns

- Find a working similar implementation in the same repo;
- understand it fully, not just copy a few lines;
- list every difference between the working and failing paths;
- check hidden dependencies, environment, ordering, and state assumptions.

## Phase 3: single-variable experiments

- Test only one hypothesis at a time;
- use the smallest, reversible change;
- do not commit multiple "possible fixes" together;
- when a hypothesis fails, back out the experiment and form a new one; do not stack on a failed patch.

## Phase 4: root-cause fix

1. Create a failing test or minimal reproduction script that captures the problem.
2. Confirm the test fails because of the target bug, not a typo or environment error.
3. Implement a single root-cause fix.
4. Run the reproduction test, related tests, and broader verification.
5. Check the problem is truly gone, not merely hidden.

## Three-failure rule

Stop when three fix hypotheses fail in a row.

Do not try a fourth patch; re-examine:

- whether the architecture fundamentally does not fit the current need;
- whether there is unknown shared state or coupling;
- whether observability is insufficient;
- whether the requirement or runtime environment was misunderstood;
- whether the system needs to be narrowed or the interface redesigned.

Explain the evidence and architectural judgment to the user before making large changes.

## External / timing issues

If evidence shows the problem comes from an external service, environment, or timing:

- record the boundaries you verified;
- add explicit timeouts, bounded retries, error states, or monitoring;
- use conditional waits instead of fixed sleeps;
- do not use "external problem" as an excuse for an unfinished investigation.
