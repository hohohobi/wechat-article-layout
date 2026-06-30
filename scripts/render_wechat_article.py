#!/usr/bin/env python3
"""Render a paste-safe WeChat Official Account HTML article.

Input is Markdown-like text with optional directives:

::compare
过去：...
现在：...
::end

::spotlight Title
paragraph...
::end
"""

from __future__ import annotations

import argparse
import html
from pathlib import Path


THEMES = {
    "blue-tech": {
        "accent": "#005fff",
        "text": "#0a0a0a",
        "body": "#4b5563",
        "muted": "#64748b",
        "paper": "#ffffff",
        "page": "#f5f7fb",
        "soft": "#f7fbff",
        "soft2": "#eef5ff",
        "line": "#dbe8ff",
        "dark": "#0b1b3a",
        "dark_text": "#d8e3f8",
        "dark_label": "#9fc3ff",
    },
    "green-service": {
        "accent": "#0f8f5f",
        "text": "#10251c",
        "body": "#4b6358",
        "muted": "#668477",
        "paper": "#ffffff",
        "page": "#f4f8f5",
        "soft": "#f3fbf7",
        "soft2": "#e7f7ee",
        "line": "#cce8da",
        "dark": "#0b2a1c",
        "dark_text": "#d6efe3",
        "dark_label": "#9ce5bf",
    },
    "warm-editorial": {
        "accent": "#b45309",
        "text": "#1f1a17",
        "body": "#5f5148",
        "muted": "#8a7568",
        "paper": "#ffffff",
        "page": "#f8f3ed",
        "soft": "#fff8ed",
        "soft2": "#fff0d6",
        "line": "#f0d7b8",
        "dark": "#3a2413",
        "dark_text": "#ffe6c7",
        "dark_label": "#ffc978",
    },
}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def para(text: str, theme: dict[str, str]) -> str:
    return (
        f'<p style="margin:0 0 14px;color:{theme["body"]};'
        'font-size:16px;line-height:1.9;">'
        f"{esc(text)}</p>"
    )


def h2(text: str, index: int, theme: dict[str, str]) -> str:
    return f"""
  <section style="margin:30px 0 16px;">
    <section style="margin:0 0 14px;">
      <span style="display:inline-block;width:28px;height:28px;border-radius:50%;background:{theme['accent']};color:#ffffff;text-align:center;line-height:28px;font-size:14px;font-weight:800;vertical-align:middle;">{index:02d}</span>
      <h2 style="display:inline;margin:0 0 0 10px;color:{theme['text']};font-size:21px;line-height:1.35;font-weight:800;vertical-align:middle;">{esc(text)}</h2>
    </section>
"""


def h3(text: str, theme: dict[str, str]) -> str:
    return (
        f'<h3 style="margin:18px 0 8px;color:{theme["text"]};'
        'font-size:18px;line-height:1.5;font-weight:800;">'
        f"{esc(text)}</h3>"
    )


def compare(old: str, new: str, theme: dict[str, str]) -> str:
    return f"""
    <section style="margin:12px 0 14px;border:1px solid {theme['line']};border-radius:10px;overflow:hidden;">
      <section>
        <p style="margin:0;padding:9px 12px;background:#f8fafc;color:{theme['muted']};font-size:14px;font-weight:800;">过去</p>
        <p style="margin:0;padding:12px 14px;color:{theme['body']};font-size:15px;line-height:1.75;">{esc(old)}</p>
      </section>
      <section style="border-top:1px solid {theme['line']};">
        <p style="margin:0;padding:9px 12px;background:{theme['soft2']};color:{theme['accent']};font-size:14px;font-weight:800;">现在</p>
        <p style="margin:0;padding:12px 14px;color:{theme['body']};font-size:15px;line-height:1.75;">{esc(new)}</p>
      </section>
    </section>
"""


def feedback(text: str, theme: dict[str, str]) -> str:
    return (
        f'<p style="margin:12px 0 18px;padding:11px 14px;background:#fafafa;'
        f'border-left:3px solid {theme["accent"]};color:#6b7280;'
        f'font-size:14px;line-height:1.7;">{esc(text)}</p>'
    )


def spotlight(title: str, body_lines: list[str], theme: dict[str, str]) -> str:
    body = "\n".join(
        f'<p style="margin:0 0 14px;color:{theme["dark_text"]};font-size:16px;line-height:1.9;">{esc(line)}</p>'
        for line in body_lines
        if line.strip()
    )
    return f"""
  <section style="margin:30px 0 20px;padding:20px 18px 6px;background:{theme['dark']};border-radius:10px;">
    <p style="margin:0 0 8px;color:{theme['dark_label']};font-size:13px;font-weight:800;">SPOTLIGHT · 站点聚焦</p>
    <h2 style="margin:0 0 12px;color:#ffffff;font-size:21px;line-height:1.35;font-weight:800;">{esc(title)}</h2>
    {body}
  </section>
"""


def render(markdown: str, title: str, subtitle: str, meta: str, style: str) -> str:
    theme = THEMES[style]
    lines = markdown.splitlines()
    body: list[str] = []
    section_open = False
    section_index = 0
    i = 0

    intro: list[str] = []
    while i < len(lines):
        raw = lines[i].strip()
        if not raw:
            i += 1
            continue
        if raw.startswith("## "):
            break
        if not raw.startswith("#"):
            intro.append(raw)
        i += 1

    if intro:
        body.append(
            f'  <section style="margin:4px 0 24px;padding:18px 18px 4px;background:{theme["soft"]};border-left:4px solid {theme["accent"]};">'
        )
        for line in intro:
            body.append("    " + para(line, theme))
        body.append("  </section>")

    while i < len(lines):
        raw = lines[i].strip()
        if not raw:
            i += 1
            continue
        if raw.startswith("## "):
            if section_open:
                body.append("  </section>")
            section_index += 1
            body.append(h2(raw[3:].strip(), section_index, theme))
            section_open = True
        elif raw.startswith("### "):
            body.append("    " + h3(raw[4:].strip(), theme))
        elif raw == "::compare":
            old = ""
            new = ""
            i += 1
            while i < len(lines) and lines[i].strip() != "::end":
                item = lines[i].strip()
                if item.startswith("过去："):
                    old = item[3:].strip()
                elif item.startswith("现在："):
                    new = item[3:].strip()
                i += 1
            body.append(compare(old, new, theme))
        elif raw.startswith("::spotlight"):
            title_text = raw.replace("::spotlight", "", 1).strip() or "站点聚焦"
            spotlight_lines: list[str] = []
            i += 1
            while i < len(lines) and lines[i].strip() != "::end":
                item = lines[i].strip()
                if item:
                    spotlight_lines.append(item)
                i += 1
            if section_open:
                body.append("  </section>")
                section_open = False
            body.append(spotlight(title_text, spotlight_lines, theme))
        elif raw.startswith("▸"):
            body.append("    " + feedback(raw, theme))
        elif raw.startswith("# "):
            pass
        else:
            body.append("    " + para(raw, theme))
        i += 1

    if section_open:
        body.append("  </section>")

    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
</head>
<body style="margin:0;background:{theme['page']};">
<section style="max-width:680px;margin:0 auto;background:{theme['paper']};padding:28px 22px 40px;box-sizing:border-box;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Microsoft YaHei',Arial,sans-serif;color:{theme['text']};">
  <p style="margin:0 0 10px;color:{theme['accent']};font-size:13px;font-weight:700;letter-spacing:.08em;">WECHAT ARTICLE · 公众号排版</p>
  <h1 style="margin:0;color:{theme['text']};font-size:30px;line-height:1.22;font-weight:800;">{esc(title)}</h1>
  <p style="margin:8px 0 16px;color:{theme['text']};font-size:21px;line-height:1.35;font-weight:700;">{esc(subtitle)}</p>
  <p style="display:inline-block;margin:0 0 24px;padding:5px 12px;border-radius:999px;background:{theme['soft2']};color:{theme['accent']};font-size:13px;font-weight:700;">{esc(meta)}</p>
{chr(10).join(body)}
</section>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Markdown-like draft file")
    parser.add_argument("--output", required=True, help="Output HTML path")
    parser.add_argument("--title", required=True)
    parser.add_argument("--subtitle", default="")
    parser.add_argument("--meta", default="")
    parser.add_argument("--style", choices=sorted(THEMES), default="blue-tech")
    args = parser.parse_args()

    source = Path(args.input).read_text(encoding="utf-8")
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render(source, args.title, args.subtitle, args.meta, args.style), encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
