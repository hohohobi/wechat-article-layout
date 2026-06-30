# WeChat Layout Patterns

## Module Selection

Use contrast when the article sells a process improvement:

- Heading: `从手动处理，到自动复用`
- Subheading: specific scenario
- Compare card:
  - `过去`: describe friction or risk
  - `现在`: describe the new workflow
- One short paragraph for effect
- Optional `▸` callout for field feedback

Use spotlight when one location, customer, or project deserves emphasis:

- Label: `SPOTLIGHT · 站点聚焦`
- Title: `某站点：自动化流程上线`
- 2-3 paragraphs only
- Use a stronger background than normal sections

Use feedback callouts sparingly:

- Keep the user's wording when provided.
- Do not convert every observation into "客户反馈".
- Good forms:
  - `▸ 这是部署现场最先被关注的功能之一，直接对应主持人形象切换频繁的制作场景。`
  - `▸ 客户反馈：「不用再反复手动处理了」。`

Use a data/keyword strip near the top when the article has strong scan points:

- `多地部署`
- `客户案例`
- `自动化流程`
- `效率提升`
- `产品落地`

## Style Variants

### blue-tech

Best for enterprise software, AI, automation, digital human, data, and government-facing deployment articles.

- Accent: `#005fff`
- Text: `#0a0a0a`, `#4b5563`
- Light background: `#f7fbff`
- Dark spotlight: `#0b1b3a`

### green-service

Best for weather services, public service, agriculture, environmental, health, and operational reliability topics.

- Accent: `#0f8f5f`
- Text: `#10251c`, `#4b6358`
- Light background: `#f3fbf7`
- Dark spotlight: `#0b2a1c`

### warm-editorial

Best for brand stories, human-centered narratives, education, and reflective summaries.

- Accent: `#b45309`
- Text: `#1f1a17`, `#5f5148`
- Light background: `#fff8ed`
- Dark spotlight: `#3a2413`

## Paste Safety Rules

- Use inline `style` on every visible block.
- Prefer `section`, `p`, `h1`, `h2`, `h3`, `span`.
- Avoid external CSS, JavaScript, web fonts, sticky layouts, animations, and CSS variables.
- Avoid complex `display:grid`; WeChat paste may flatten it.
- Use simple borders and backgrounds for visual hierarchy.
- Keep all images local or user-provided; otherwise use text modules instead of decorative images.
