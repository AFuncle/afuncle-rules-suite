# Completion contract

The final response should be short and auditable. Use detail appropriate to the task complexity, but never omit evidence and limitations.

## Standard format

### Conclusion

What result was actually solved; if only partly done, state the boundary directly.

### Project logic

Why this change fits the current project main line, and which strategy conclusion it was: DO NOW / NARROW / VALIDATE FIRST / DEFER / DO NOT DO.

### Changes

List the key files and behavior changes; do not restate the diff line by line.

### Verification evidence

Write the commands/actions you actually ran this session and their results, for example:

```text
pytest tests/foo/test_bar.py -q — 12 passed
npm run typecheck — passed
Playwright: create → edit → error retry flow — passed; console 0 errors
```

### Unverified

Write "none" if there is nothing; otherwise state the reason, the risk, and the precise follow-up command.

### Risk and rollback

STANDARD: write only the real remaining risk; HIGH-RISK: write the rollback and monitoring signals.

### Next highest-value goal

At most one. Explain why it is more valuable than other follow-ups. Write "no expansion needed" when there is no obvious benefit.

## Forbidden phrasing

Do not say, without matching evidence:

- fully solved;
- definitely correct;
- all tests pass;
- no risk;
- a given tool was used;
- all scenarios verified.
