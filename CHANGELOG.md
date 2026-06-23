# Changelog

## 1.2.0 — 2026-06-23

- Rewrote both descriptions in the Anthropic-recommended trigger style (third-person "Use when…", explicit positive and negative triggers) for more reliable triggering on Claude and Codex; raised the validator description limit to the standard 1024 with a >700 advisory and a single-line check.
- Added `references/subagents-and-delegation.md` (both editions): when-to-delegate, platform routing (Claude Task/worktrees vs sequential fallback), context hygiene, two-stage per-unit review, and integration verification — adapted from Superpowers, kept portable with an honest fallback.
- Fixed `--bootstrap` to merge skill names instead of going stale: installing one language then the other now lists both in `CLAUDE.md`/`AGENTS.md`; verified by an added self-test step.
- Corrected the Codex docs: skills are GA in CLI/IDE/app (no feature flag); documented `.agents/skills` discovery, restart-to-refresh, and disabling via `[[skills.config]]`.
- `repo_baseline.py`: guarded git commands behind `git rev-parse --is-inside-work-tree`; non-git roots now report cleanly instead of dumping git usage.
- Removed `__pycache__`/`*.pyc` from the source tree.
- Hardened `upsert_bootstrap`: it keys off the regex match instead of a substring check, so a hand-edited `CLAUDE.md`/`AGENTS.md` with broken/out-of-order markers no longer crashes with a traceback. When no well-formed block is found, stray marker lines are stripped before appending, leaving exactly one clean block while preserving the user's other content.

## 1.1.0 — 2026-06-23

- Split into two self-contained editions: `afuncle-rules` (English, authoritative) and `afuncle-rules-zh` (Chinese), each a full skill package.
- Translated `SKILL.md`, references, and evals to English for the primary edition; restored the Chinese edition faithfully from the original `engineering-command-center` document.
- Installer: added `--lang en|zh|both`; copies now ignore `.DS_Store`/`__pycache__`; `tree_hash` excludes junk files so idempotency is stable.
- README split into bilingual `README.md` / `README.zh.md`, with the Codex `[features] skills = true` enablement step and clarified trigger mechanics.
- `validate_skill.py`: aligned the description limit with Codex (≤ 500), with a >200 context-budget warning; normalized line endings.
- `self_test.py`: now installs and verifies both editions on both targets.
- Removed `.DS_Store` from the repo and added `.gitignore`; dropped an unused import in `install.py`.

## 1.0.0 — 2026-06-23

- Replaced a 616-line monolithic rule file with progressive disclosure.
- Added QUICK / STANDARD / HIGH-RISK task modes.
- Added an explicit strategy decision gate and next-value target.
- Added root-cause debugging and three-failed-hypotheses stop rule.
- Added proportional Red-Green-Refactor and fresh-evidence completion gate.
- Corrected frontend routing for landing pages versus product dashboards.
- Added independent code review and high-risk rollback rules.
- Added Claude/Codex installer, Codex metadata, validation, baseline helper, self-test, and behavioral evals.
