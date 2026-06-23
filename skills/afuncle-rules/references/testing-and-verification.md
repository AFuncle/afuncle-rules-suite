# Testing and verification

## 1. Tests are driven by risk

Prioritize covering:

- core business rules;
- bug regressions;
- permission and data boundaries;
- state transitions;
- data transformations;
- errors and timeouts;
- third-party adapters;
- migrations and compatibility;
- costly or irreversible paths.

Do not chase meaningless coverage numbers. Tests should prove behavior, not just that a mock was called.

## 2. Fresh-evidence rule

Re-run the most relevant checks before the final claim. Only results actually obtained in this session count as completion evidence.

Forbidden:

- "it passed before";
- "it should pass in theory";
- "the code is simple, it can't be wrong";
- reading the test file but not running it;
- treating a passing lint as functional correctness.

## 3. Verification ladder

Run a combination, fast to slow, that covers the risk:

1. a single reproduction/targeted test;
2. tests for the target file or module;
3. tests for the affected package;
4. type checks;
5. lint/format check;
6. build;
7. integration/E2E;
8. browser/Playwright or real API;
9. full regression (when high-risk or required by the project).

Do not run the slowest full suite first for no reason, and do not run only the narrowest test while ignoring obvious cross-module impact.

## 4. Expected output

Write the command and success criterion in the plan. For example:

```text
pytest tests/path/test_feature.py -q
Expected: the target regression test goes from FAIL to PASS, with no new warnings.
```

When the actual result does not match, explain the difference first; do not quietly lower the bar.

## 5. Frontend verification matrix

Check at least those relevant to the change:

- loading;
- empty;
- error;
- success;
- disabled / hover / focus / pressed;
- keyboard;
- responsive;
- light / dark;
- slow network or failed request;
- console errors;
- state after URL change/refresh.

Visual changes need real render evidence; do not infer from JSX/CSS alone.

## 6. When tests cannot be run

Record explicitly:

- what environment, service, credential, or data is missing;
- which alternative checks were run;
- which risks remain;
- the precise commands and steps the user can run.

In this case you may say "implementation done but not fully verified," not "certainly correct."

## 7. Regression review

After verification, check:

- whether new warnings, log noise, or flaky behavior were added;
- whether error copy/status codes/return structures changed;
- whether unnecessary network requests, renders, queries, or dependencies were added;
- whether a test-only production interface was left behind;
- whether a failure path was missed.
