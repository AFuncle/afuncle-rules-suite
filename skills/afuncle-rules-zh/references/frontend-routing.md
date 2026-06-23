# Frontend routing

前端规则必须匹配界面类型。不要把一种审美模板强行套到所有产品。

## 1. 先做 Design Read

在改 UI 前用一句话内部或对用户说明：

```text
这是一个 [界面类型]，面向 [受众]，核心任务是 [任务]，应采用 [设计语言]，信息密度为 [低/中/高]。
```

再确认现有品牌、设计系统、组件库、主题和可访问性约束。

## 2. Skill 路由

### A. 新建营销页、Landing Page、Portfolio、Editorial 页面

使用 `design-taste-frontend`。

吸收：brief inference、设计语言、variance/motion/density、anti-default、真实设计系统选择和 pre-flight。

不要机械使用其默认参数；受众、品牌、性能和可访问性优先。

### B. 已有网站或应用的视觉升级

使用 `redesign-existing-projects`。

顺序：

1. Scan 现有技术栈和 UI 模式；
2. Diagnose 具体弱点和缺失状态；
3. Targeted fix，不从零重写。

保留路由、API、表单顺序、导航、状态和业务流程，除非目标明确要求改变。

### C. Dashboard、Admin、数据表、运营后台、多步骤产品 UI

**不要把 `design-taste-frontend` 的 landing-page 规则作为默认。**

优先使用：

- 项目现有设计系统和组件；
- `web-design-guidelines` 做可访问性、表单、焦点、性能、导航、主题和交互审查；
- 对 React/Next 性能问题按需使用 `react-best-practices`；
- 选择性吸收 taste 的 anti-slop、层级、排版和 audit-first 思路。

默认目标：

- 高可扫描性；
- 合理信息密度；
- 快速操作；
- 明确状态；
- 少装饰、少认知负担；
- 数据和动作优先于营销叙事。

不要强制 AIDA、电影式章节、大留白、滚动劫持或 GSAP。

### D. 明确要求实验性、高动效的 GPT/Codex 营销体验

可以使用 `gpt-taste`，但这是用户明确选择的风格，不是通用质量标准。

先检查性能、移动端、reduced-motion、内容可读性和维护成本。

## 3. Existing-project audit

修改前检查：

- 字体、字号、行高、数字对齐；
- 颜色 token、对比度和主题一致性；
- 布局、容器、栅格和响应式；
- 导航和当前状态；
- loading / empty / error / success；
- focus、keyboard、touch 和 reduced motion；
- import 是否真实存在；
- 组件复用和样式约定。

只修与目标相关的弱点，不把局部任务扩成全面 redesign。

## 4. Anti-slop，但不反模式教条

避免无上下文默认：

- AI 紫蓝渐变；
- 三张等宽卡片；
- 全部大圆角和阴影；
- 空洞 hero；
- 过度 glassmorphism；
- 无意义动画；
- 假数据、Lorem Ipsum 和通用口号；
- 只有 happy path。

但不要为了“反模板”故意制造不一致、奇怪字体、过度非对称或难操作界面。

## 5. 实现与验证

- 先检查 `package.json` / 锁文件，不能幻觉 import。
- 一个项目保持一个主要设计系统和图标家族。
- 使用语义 HTML、可见 focus、正确 label/aria、真实 alt。
- 动画优先 transform/opacity，并支持 `prefers-reduced-motion`。
- 数据密集视图关注虚拟化、表格滚动、固定列/头、空状态和窄屏策略。
- 使用 Playwright 或浏览器检查真实渲染、交互、控制台和关键状态。

最终报告指出使用了哪个前端路由，以及为什么它适合该界面。
