# Frontend routing

Frontend rules must match the surface type. Do not force one aesthetic template onto every product.

## 1. Do a Design Read first

Before changing UI, state in one sentence (internally or to the user):

```text
This is a [surface type], for [audience], whose core task is [task], should use [design language], with [low/medium/high] information density.
```

Then confirm the existing brand, design system, component library, theme, and accessibility constraints.

## 2. Skill routing

### A. New marketing pages, landing pages, portfolios, editorial pages

Use `design-taste-frontend`.

Absorb: brief inference, design language, variance/motion/density, anti-default, real design-system selection, and pre-flight.

Do not mechanically use its default parameters; audience, brand, performance, and accessibility come first.

### B. Visual upgrade of an existing website or app

Use `redesign-existing-projects`.

Order:

1. Scan the existing stack and UI patterns;
2. Diagnose specific weaknesses and missing states;
3. Targeted fix, do not rewrite from scratch.

Preserve routing, APIs, form order, navigation, state, and business flows unless the goal explicitly requires change.

### C. Dashboard, admin, data tables, ops backends, multi-step product UI

**Do not use `design-taste-frontend`'s landing-page rules as the default.**

Prefer:

- the project's existing design system and components;
- `web-design-guidelines` for accessibility, forms, focus, performance, navigation, theme, and interaction review;
- `react-best-practices` as needed for React/Next performance issues;
- selectively absorb taste's anti-slop, hierarchy, typography, and audit-first ideas.

Default goals:

- high scannability;
- reasonable information density;
- fast actions;
- clear states;
- less decoration, less cognitive load;
- data and actions over marketing narrative.

Do not force AIDA, cinematic chapters, large whitespace, scroll hijacking, or GSAP.

### D. Explicitly requested experimental, high-motion GPT/Codex marketing experiences

You may use `gpt-taste`, but this is a style the user explicitly chose, not a general quality standard.

First check performance, mobile, reduced-motion, content readability, and maintenance cost.

## 3. Existing-project audit

Before changing, check:

- font, size, line height, numeric alignment;
- color tokens, contrast, and theme consistency;
- layout, container, grid, and responsiveness;
- navigation and current state;
- loading / empty / error / success;
- focus, keyboard, touch, and reduced motion;
- whether imports actually exist;
- component reuse and style conventions.

Fix only the weaknesses relevant to the goal; do not expand a local task into a full redesign.

## 4. Anti-slop, but not anti-pattern dogma

Avoid context-free defaults:

- AI purple-blue gradients;
- three equal-width cards;
- all large rounded corners and shadows;
- empty hero;
- excessive glassmorphism;
- meaningless animation;
- fake data, Lorem Ipsum, and generic slogans;
- happy path only.

But do not deliberately create inconsistency, odd fonts, excessive asymmetry, or hard-to-use interfaces just to "break the template."

## 5. Implementation and verification

- Check `package.json` / lockfiles first; do not hallucinate imports.
- Keep one primary design system and icon family per project.
- Use semantic HTML, visible focus, correct label/aria, and real alt.
- Prefer transform/opacity for animation, and support `prefers-reduced-motion`.
- For data-dense views, mind virtualization, table scrolling, fixed columns/headers, empty states, and narrow-screen strategy.
- Use Playwright or a browser to check real rendering, interaction, console, and key states.

The final report states which frontend route was used and why it fits the surface.
