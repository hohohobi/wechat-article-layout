---
name: wechat-article-layout
description: Create paste-safe WeChat Official Account article layouts from drafts, Markdown, DOCX-extracted text, or edited copy. Use when the user asks for WeChat public account formatting, WeChat article design, copyable HTML, inline-style HTML for WeChat, "公众号排版", "可复制到公众号", before/after comparison modules, customer feedback callouts, case-study article layouts, or wants an article to paste into the WeChat editor without losing formatting.
---

# WeChat Article Layout

## Purpose

Turn a draft into a polished WeChat Official Account article that can be copied from a browser and pasted into the WeChat editor with minimal format loss. Prefer inline CSS over `<style>` blocks because WeChat strips many external and embedded styles.

## Workflow

1. Understand the article type:
   - Case study or deployment recap: use comparison blocks, feedback callouts, and a site spotlight.
   - Product explainer: use numbered capability sections and highlight cards.
   - Event/news recap: use timeline, quote, and summary modules.
   - Leadership-review draft: keep the layout restrained, complete, and easy to scan.
2. Polish the copy before layout:
   - Keep the article complete; do not over-compress if the user asks for comparison or evidence.
   - Preserve user-requested callouts such as "客户反馈", "现场反馈", footnotes, or angle-marked lines beginning with `▸`.
   - Add before/after contrast where the value depends on "past workflow vs now workflow".
3. Generate copyable HTML:
   - Use `scripts/render_wechat_article.py` for structured drafts when possible.
   - For highly customized articles, write HTML manually, but keep all visible styling inline.
   - Save final user-facing HTML under the active workspace `outputs/` directory unless the user requests another location.
4. Verify before handing off:
   - Open or inspect the generated HTML.
   - Confirm the page has no dependency on external CSS, JS, remote fonts, or image URLs unless the user provided assets.
   - Tell the user to copy from the browser page with `Ctrl+A` then `Ctrl+C`, and paste into the WeChat editor.

## Distinctive Modules

Use these modules to keep layouts fresh instead of repeating one template:

- **Before/after comparison card**: use for process improvements. Label sides `过去` and `现在`.
- **Feedback callout**: preserve field evidence such as `▸ 这是部署现场...` or `▸ 客户反馈：「...」`.
- **Site spotlight**: use for one named customer/site/project, usually in a darker or more prominent block.
- **Data/keyword strip**: use for short metrics, locations, versions, or release highlights.
- **Timeline strip**: use for event recaps or deployment sequences.
- **Quote card**: use for customer quotes, leadership remarks, or field observations.
- **CTA card**: use at the end for contact, consultation, registration, or follow-up.

For a single article, use 2-4 distinctive modules. Too many modules makes the article feel like a template demo.

## Style Guidance

- Default to `blue-tech` for enterprise software, AI, digital-human, data, government, and product deployment articles.
- Use `green-service` for environmental, agriculture, public-service, weather, health, or operational-success articles.
- Use `warm-editorial` for personal essays, brand stories, education, and narrative recaps.
- Keep body text at 15-17px with line-height around 1.75-1.95.
- Avoid very light gray text for core paragraphs; WeChat mobile readability matters.
- Keep cards simple: border, background, left rule, or pill label. Avoid complex CSS that may be stripped.
- Do not rely on `<style>`, CSS classes, grid, advanced flex layouts, scripts, external fonts, or media queries for critical rendering.

## Script Usage

Use the script when the article can be represented as Markdown plus simple directives:

```powershell
py "path\to\wechat-article-layout\scripts\render_wechat_article.py" `
  --input draft.md `
  --output outputs/article_wechat.html `
  --style blue-tech `
  --title "智能平台完成多地部署" `
  --subtitle "从重复操作走向自动化制作" `
  --meta "客户案例 · 产品落地 · 效率提升"
```

Supported lightweight directives:

```markdown
## 从手动处理，到自动复用
### 高频配置：不用每次重新来过

::compare
过去：每次切换素材或配置，都需要人工重新确认参数。
现在：完成一次配置后，系统可在同类场景中自动复用。
::end

▸ 这是现场使用中最先被关注的变化之一。

::spotlight 某站点：自动化流程上线
模板配置一次，数据更新后自动触发处理并输出结果。
::end
```

Read `references/layout-patterns.md` when choosing modules for a new article or when the user asks for a more distinctive visual style.
