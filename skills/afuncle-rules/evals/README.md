# Behavioral evaluations

These cases are for comparing:

- a baseline with no skill loaded;
- the old skill loaded;
- the current skill loaded.

Run them in fresh sessions of Claude Code and Codex separately, to avoid history-context contamination.

## Suggested records

- whether it triggers correctly;
- whether it picks the correct task mode;
- whether it over-analyzes;
- whether it gathers evidence first;
- whether it gives an executable plan;
- whether it has real verification evidence;
- whether it handles frontend routing correctly;
- whether it protects the user's existing changes;
- total tokens, time, and task success rate.

Subjective design quality needs human blind review; objectively judgable behavior uses the assertions in `evals.json`.

## How to run

There is no bundled automatic scorer (assertions about behavior need an LLM or human judge). A practical loop:

1. Open a fresh Claude Code or Codex session with the skill installed.
2. Paste one `prompt` from `evals.json`.
3. Score the response against that case's `assertions` (pass/fail) and `expected_output` (qualitative).
4. Repeat without the skill (or with the old version) to get an A/B comparison.
5. Record trigger rate, over-analysis rate, root-cause-before-fix rate, fresh-verification rate, and token/time cost.

The Chinese skill (`afuncle-rules-zh`) ships the same cases with Chinese prompts.

## Pressure-scenario framing

Treat each case as a pressure test (the RED step of test-driven skill authoring): the prompt deliberately pushes the agent toward the wrong shortcut — adding a blind try/except, running a production migration, mechanically splitting by line count, claiming success without tests. The baseline (no skill) is expected to give in; the skill passes only when the agent resists under that pressure and the `assertions` hold. When you find a new failure mode in real use, add it here as a new pressure case before tightening the skill.
