# 研究来源与吸收内容

调研日期：2026-06-23。GitHub 星数会持续变化，下列数值仅表示调研时页面显示值。

本套件没有复制或捆绑第三方 Skill；只提炼工作流思想和公开接口约定，并使用原创表述重新设计。

## 核心来源

### obra/superpowers — 约 236k stars

地址：https://github.com/obra/superpowers

吸收：

- 设计前门禁；
- 规格 → 计划 → 执行的分段流程；
- 小任务颗粒度；
- Red-Green-Refactor；
- 系统化调试；
- 完成前验证；
- 代码审查和 worktree 思路。

未照搬：对所有任务强制等待用户逐段批准。新版只在高影响歧义或不可逆动作前要求确认，避免阻塞自主执行。

### anthropics/skills — 约 154k stars

地址：https://github.com/anthropics/skills

吸收：

- `SKILL.md + references + scripts + evals`；
- 渐进披露；
- 主 Skill 保持精简；
- description 负责触发边界；
- 使用真实测试提示做有/无 Skill 对照评测。

### multica-ai/andrej-karpathy-skills — 约 180k stars

地址：https://github.com/multica-ai/andrej-karpathy-skills

吸收：

- Think Before Coding；
- Simplicity First；
- Surgical Changes；
- Goal-Driven Execution。

### Leonxlnx/taste-skill — 约 49k stars

地址：https://github.com/Leonxlnx/taste-skill

吸收：

- 先判断页面类型、受众和设计语言；
- anti-slop；
- 设计 variance / motion / density 的显式判断；
- 已有项目先 scan / diagnose / targeted fix；
- 前端依赖和状态完整性检查。

关键修正：默认 `design-taste-frontend` 不适合 dashboard、data table 和多步骤产品 UI，因此新版使用前端路由而不是全局强制。

### vercel-labs/agent-skills — 约 28k stars

地址：https://github.com/vercel-labs/agent-skills

吸收：

- 专项规则按影响级别排序；
- React/Next 性能审查；
- Web UI 的可访问性、表单、焦点、动画、图片、性能、导航和主题审查。

### trailofbits/skills — 约 5.8k stars

地址：https://github.com/trailofbits/skills

吸收：

- 安全审查和差异审查分离；
- 先建立审计上下文；
- 对高风险工作流设置明确门禁；
- 必要时用第二意见审查；
- Claude/Codex 双端分发思路。

### agentskills/agentskills

地址：https://github.com/agentskills/agentskills

吸收：开放 Agent Skills 文件结构和渐进加载模型。

## 官方平台文档

### OpenAI Codex Agent Skills

地址：https://developers.openai.com/codex/skills

吸收：

- Skill 为 `SKILL.md` 加可选 scripts/references/assets；
- description 要简洁、边界清楚、关键词前置；
- Codex 支持显式和隐式调用；
- 可选 `agents/openai.yaml`；
- 技能列表有上下文预算，因此不能写冗长 description。

### OpenAI Codex AGENTS.md

地址：https://developers.openai.com/codex/guides/agents-md

吸收：将项目专属规则留在 `AGENTS.md`，通用工作流放 Skill；避免把完整 Skill 重复写入入口文件。

### Claude Code Skills

地址：https://code.claude.com/docs/en/skills

吸收：

- 项目级 `.claude/skills/<name>/SKILL.md`；
- 用户级 `~/.claude/skills/<name>/SKILL.md`；
- 支持 companion files 和按需加载；
- 主文件保持精炼，详细资料放 references。
