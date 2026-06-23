# Code review gate

Review happens in two rounds, to avoid "beautiful code that did the wrong thing."

## Round 1: goal and spec conformance

Check:

- whether it meets every done criterion in the outcome contract;
- whether any error or boundary scenario was missed;
- whether unrequested behavior was added;
- whether non-goals and compatibility were preserved;
- whether tests cover the real requirement;
- whether the strategy conclusion and final implementation are consistent.

If Round 1 fails, do not move to the "polish the code" discussion.

## Round 2: engineering quality

Check:

- whether the root cause is truly resolved;
- whether complexity is the lowest necessary;
- responsibility and dependency direction;
- naming and readability;
- error handling, transactions, and concurrency;
- security, privacy, and performance;
- resource release, retries, and timeouts;
- test quality and flaky risk;
- debug traces, dead code, and unrelated diffs;
- whether docs note only the necessary changes.

## Severity

- **P0**: security incident, data corruption, production outage, or a definite severe error. Must block.
- **P1**: core behavior error, major regression, high-risk compatibility issue. Must block.
- **P2**: important maintainability, boundary, or performance issue. Solve this time first; if deferred, it must be stated.
- **P3**: non-blocking improvement, style, or minor optimization. Do not use it to expand scope.

## Diff tracing

For each change block ask:

- which goal or necessary cleanup does it correspond to?
- would removing it affect the done criteria?
- does it mix in an unrelated refactor?
- is there a smaller implementation?

A diff you cannot explain should be removed or stated separately.

## Independent second opinion

For HIGH-RISK, complex architecture, or large diffs, you may use an independent review agent/model for a second opinion, but:

- provide the outcome contract, diff, test evidence, and known risks;
- do not treat the second model's opinion as fact;
- verify every finding back against code and evidence;
- do not upload secrets or restricted code to an unapproved external service.

## Completion gate

Allow a completion claim only when P0/P1 are zero, the done criteria have evidence, and the diff scope is explainable.
