# AFUncle Rules（中文）

一套面向 Claude Code 与 OpenAI Codex 的通用 AI 编程决策与执行 Skill。

English version: [README.md](README.md).

它不是“更多规则的堆叠”，而是一套按风险分级、按任务路由、以证据闭环的软件工程工作流：

**证据 → 决策 → 计划 → 最小改动 → 验证 → 审查 → 复盘**

## 两个语言版本

本套件提供两个行为一致、各自独立的 skill 包：

| 版本 | Skill 名称 | 源目录 |
| --- | --- | --- |
| 英文 | `afuncle-rules` | `skills/afuncle-rules/` |
| 中文 | `afuncle-rules-zh` | `skills/afuncle-rules-zh/` |

用 `--lang en|zh|both` 选择安装其中一个或两个。

## 核心能力

- 从项目全局判断一个功能是否值得做、是否符合当前主线。
- 根据 QUICK / STANDARD / HIGH-RISK 三种模式控制分析深度。
- 优先使用 CodeGraph 理解调用链；不可用时有明确降级路径。
- Bug 先找根因，再提出修复；禁止猜测式修改。
- 新行为和高回归风险修改优先采用 Red-Green-Refactor。
- 前端根据页面类型路由到正确的 taste-skill，而不是一刀切。
- 高风险变更必须具备风险清单、回滚方案和确认边界。
- 完成前要求新鲜的测试证据、diff 审查和未验证项声明。
- 提供跨平台安装器、静态验证脚本、仓库基线脚本和行为测试集。

## 目录结构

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
│   ├── afuncle-rules/          # 英文 skill (name: afuncle-rules)
│   └── afuncle-rules-zh/       # 中文 skill (name: afuncle-rules-zh)
│       ├── SKILL.md
│       ├── SPEC.md
│       ├── agents/openai.yaml
│       ├── evals/evals.json
│       ├── references/
│       └── scripts/
└── scripts/
    └── install.py
```

## 安装到项目

在本目录运行：

```bash
# 仅英文（默认）
python scripts/install.py --target both --scope project --project /path/to/project --bootstrap

# 仅中文
python scripts/install.py --target both --scope project --lang zh --project /path/to/project --bootstrap

# 中英两版
python scripts/install.py --target both --scope project --lang both --project /path/to/project --bootstrap
```

安装位置：

- Claude Code：`<project>/.claude/skills/<skill 名>/`
- Codex：`<project>/.agents/skills/<skill 名>/`

`--bootstrap` 会以带标记的方式向现有 `CLAUDE.md` 和 `AGENTS.md` 追加一小段入口说明，不会覆盖原文件。

## 安装到用户级目录

```bash
python scripts/install.py --target both --scope user --lang both
```

安装位置：

- Claude Code：`~/.claude/skills/<skill 名>/`
- Codex：`~/.agents/skills/<skill 名>/`

如果目标已存在，安装器默认停止。确认要更新时使用 `--force`（更新前会创建带时间戳的备份）：

```bash
python scripts/install.py --target both --scope project --project . --lang both --force
```

## 启用与触发

### Codex

Skills 已在 Codex CLI、IDE 扩展和 App 中通用，无需任何开关。Codex 会从当前工作目录向上扫描到仓库根的 `.agents/skills`，用户级则扫描 `~/.agents/skills`。新装的 skill 若未出现，重启 Codex。

可用 `$afuncle-rules-zh`（或 `$afuncle-rules`）显式触发，也可依靠 description 自动触发。如需禁用某个 skill 但不删除，在 `~/.codex/config.toml` 添加并重启：

```toml
[[skills.config]]
path = "/absolute/path/to/.agents/skills/afuncle-rules-zh/SKILL.md"
enabled = false
```

### Claude Code

Claude Code 从 `<project>/.claude/skills/` 和 `~/.claude/skills/` 加载 skill。安装后重启或重载会话。触发由 skill description 驱动（自动），或显式要求使用，例如：

```text
请使用 afuncle-rules-zh 处理这个任务……
```

中文优先的任务用 `afuncle-rules-zh`；英文任务用 `afuncle-rules` 触发更稳定。

## 前端配套 Skill

本 Skill 不复制第三方前端 Skill，而是根据任务类型正确路由。按需安装：

```bash
npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"
npx skills add https://github.com/Leonxlnx/taste-skill --skill "redesign-existing-projects"
npx skills add vercel-labs/agent-skills --skill "web-design-guidelines"
```

可选：只有明确要求高动效、营销型、实验性 Codex 前端时再安装 `gpt-taste`：

```bash
npx skills add https://github.com/Leonxlnx/taste-skill --skill "gpt-taste"
```

注意：`design-taste-frontend` 当前明确偏向 landing page、portfolio 和 redesign，并不适合作为 dashboard、data table、多步骤产品 UI 的无条件默认规则。本套 Skill 已处理这个路由冲突。

## 验证

对每个版本运行静态验证和安装自测：

```bash
python skills/afuncle-rules/scripts/validate_skill.py
python skills/afuncle-rules-zh/scripts/validate_skill.py
python skills/afuncle-rules/scripts/self_test.py
```

行为测试用例位于：

```text
skills/afuncle-rules/evals/evals.json       # 英文 prompt
skills/afuncle-rules-zh/evals/evals.json    # 中文 prompt
```

这些用例用于在 Claude 与 Codex 的全新会话中做 A/B 测试。静态验证通过不等于行为一定完美；真正可靠的版本应持续用行为测试迭代。
