# AFUncle Rules Specification

## Objective

Provide one portable orchestration skill for Claude Code and OpenAI Codex that improves non-trivial software work without turning every task into a heavyweight ceremony.

## In scope

- Feature design and implementation
- Bug diagnosis and repair
- Refactoring and architecture changes
- Frontend and UX changes
- API, database, integration, security, and production-risk work
- Code review and verification

## Required invariants

1. Project-specific rules outrank this skill.
2. The agent must classify risk before selecting process depth.
3. No bug fix may be proposed before root-cause evidence.
4. No completion claim may be made without fresh validation evidence.
5. Irreversible high-risk actions require explicit confirmation.
6. Existing user changes must be preserved.
7. Frontend skills must be routed by surface type; landing-page aesthetics must not be forced onto product dashboards.
8. The main `SKILL.md` must remain below 500 lines; details belong in references.
9. Tools must never be claimed unless actually used.
10. The final response must identify the next highest-value goal or explicitly state that no follow-up is justified.

## Non-goals

- Replacing repository-specific architecture documentation
- Enforcing one programming language, framework, test runner, or design system
- Forcing TDD on generated files, pure configuration, or disposable exploration without considering context
- Forcing user approval for every low-risk step
- Automatically deploying, migrating, deleting, rotating credentials, or changing production state
- Bundling or vendoring third-party skills

## Success measures

Behavioral evaluations should measure:

- Correct trigger rate on non-trivial coding work
- Low over-analysis rate on trivial work
- Root-cause-before-fix rate
- Fresh-verification-before-completion rate
- High-risk approval and rollback-plan rate
- Correct frontend routing rate
- Preservation of dirty working-tree changes
- Honest fallback when tools are unavailable
- Token/time overhead versus task success improvement
