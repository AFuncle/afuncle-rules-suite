# AFUncle Rules

A portable AI-coding decision-and-execution skill for Claude Code and OpenAI Codex.

中文版见 [README.zh.md](README.zh.md).

It is not "a bigger pile of rules," but a risk-graded, task-routed, evidence-closed software-engineering workflow:

**evidence → decision → plan → smallest change → verification → review → retrospective**

## Two language editions

The suite ships two self-contained skill packages with identical behavior:

| Edition | Skill name | Source directory |
| --- | --- | --- |
| English | `afuncle-rules` | `skills/afuncle-rules/` |
| Chinese | `afuncle-rules-zh` | `skills/afuncle-rules-zh/` |

Install one or both with `--lang en|zh|both`.

## Core capabilities

- Judge from the whole project whether a feature is worth doing and fits the current main line.
- Control analysis depth with QUICK / STANDARD / HIGH-RISK modes.
- Prefer CodeGraph to understand call chains, with an explicit fallback path when it is unavailable.
- Find the root cause before fixing a bug; no guess-driven changes.
- Prefer Red-Green-Refactor for new behavior and high-regression-risk changes.
- Route frontend work to the correct taste-skill by surface type, not one-size-fits-all.
- Require a risk list, rollback plan, and confirmation boundary for high-risk changes.
- Require fresh test evidence, a diff review, and an unverified-items statement before declaring done.
- Provide a cross-platform installer, static validation, a repo-baseline helper, and behavioral evals.

## Directory layout

```text
afuncle-rules-suite/
├── AGENTS.md
├── CLAUDE.md
├── ANALYSIS.md
├── SOURCES.md
├── README.md
├── README.zh.md
├── VERSION
├── skills/
│   ├── afuncle-rules/          # English skill (name: afuncle-rules)
│   └── afuncle-rules-zh/       # Chinese skill (name: afuncle-rules-zh)
│       ├── SKILL.md
│       ├── SPEC.md
│       ├── agents/openai.yaml
│       ├── evals/evals.json
│       ├── references/
│       └── scripts/
└── scripts/
    └── install.py
```

## Install to a project

From this directory:

```bash
# English only (default)
python scripts/install.py --target both --scope project --project /path/to/project --bootstrap

# Chinese only
python scripts/install.py --target both --scope project --lang zh --project /path/to/project --bootstrap

# Both editions
python scripts/install.py --target both --scope project --lang both --project /path/to/project --bootstrap
```

Install locations:

- Claude Code: `<project>/.claude/skills/<skill-name>/`
- Codex: `<project>/.agents/skills/<skill-name>/`

`--bootstrap` appends a small, marker-wrapped pointer to existing `CLAUDE.md` and `AGENTS.md`; it never overwrites the originals.

## Install to the user directory

```bash
python scripts/install.py --target both --scope user --lang both
```

Install locations:

- Claude Code: `~/.claude/skills/<skill-name>/`
- Codex: `~/.agents/skills/<skill-name>/`

If the target already exists, the installer stops by default. To update, use `--force` (a timestamped backup is created first):

```bash
python scripts/install.py --target both --scope project --project . --lang both --force
```

## Enable and trigger

### Codex

Skills are generally available in the Codex CLI, IDE extension, and app — no feature flag is needed. Codex scans `.agents/skills` from the current working directory up to the repo root, plus `~/.agents/skills` for user scope. Restart Codex if a newly installed skill does not appear.

Trigger explicitly with `$afuncle-rules` (or `$afuncle-rules-zh`), or rely on automatic triggering via the skill description. To disable a skill without deleting it, add to `~/.codex/config.toml` and restart:

```toml
[[skills.config]]
path = "/absolute/path/to/.agents/skills/afuncle-rules/SKILL.md"
enabled = false
```

### Claude Code

Claude Code loads skills from `<project>/.claude/skills/` and `~/.claude/skills/`. Restart or reload the session after installing. Triggering is driven by the skill description (automatic) or by explicitly asking to use the skill, e.g.:

```text
Use the afuncle-rules skill to analyze and implement this feature...
```

The English skill triggers most reliably on English task descriptions; use `afuncle-rules-zh` for Chinese-first work.

## Frontend companion skills

This skill does not vendor third-party frontend skills; it routes by task type. Install on demand:

```bash
npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"
npx skills add https://github.com/Leonxlnx/taste-skill --skill "redesign-existing-projects"
npx skills add vercel-labs/agent-skills --skill "web-design-guidelines"
```

Optional, only when an explicitly high-motion, marketing, experimental Codex frontend is requested:

```bash
npx skills add https://github.com/Leonxlnx/taste-skill --skill "gpt-taste"
```

Note: `design-taste-frontend` currently leans toward landing pages, portfolios, and redesigns, and is not a good unconditional default for dashboards, data tables, or multi-step product UI. This skill already handles that routing conflict.

## Validation

Run static validation and the installer self-test for each edition:

```bash
python skills/afuncle-rules/scripts/validate_skill.py
python skills/afuncle-rules-zh/scripts/validate_skill.py
python skills/afuncle-rules/scripts/self_test.py
```

Behavioral test cases live in:

```text
skills/afuncle-rules/evals/evals.json       # English prompts
skills/afuncle-rules-zh/evals/evals.json    # Chinese prompts
```

These are for A/B testing in fresh Claude and Codex sessions. Passing static validation does not guarantee perfect behavior; a truly reliable version should be iterated with behavioral testing.
