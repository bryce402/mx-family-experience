#!/usr/bin/env python3
"""
Build a single self-contained, offline-capable HTML dashboard (docs/index.html)
for GitHub Enterprise Pages from live/*.md, changelog/, and watches/mx-family-experience.json.

Zero external dependencies (Python 3 standard library only).
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path


def parse_utc_to_kst(utc_str: str) -> str:
    if not utc_str:
        return "-"
    try:
        dt = datetime.fromisoformat(utc_str.replace("Z", "+00:00"))
        kst = dt.astimezone(timezone(timedelta(hours=9)))
        return kst.strftime("%Y-%m-%d %H:%M KST")
    except ValueError:
        return utc_str


def slugify(text: str) -> str:
    clean = re.sub(r"<[^>]+>", "", text)
    clean = re.sub(r"[^\w\s-]", "", clean, flags=re.UNICODE).strip().lower()
    return re.sub(r"[-\s]+", "-", clean) or "section"


def render_inline(text: str, tab_id: str, in_table: bool = False) -> str:
    """Render inline markdown: code, links, bold, italic, [n] citations."""
    placeholders: list[str] = []

    def hold(fragment: str) -> str:
        idx = len(placeholders)
        placeholders.append(fragment)
        return f"\x00PH{idx}\x00"

    # 1. Inline code
    def repl_code(m: re.Match[str]) -> str:
        return hold(f"<code>{html.escape(m.group(1))}</code>")

    text = re.sub(r"`([^`]+)`", repl_code, text)

    # 2. Markdown links [label](url)
    def repl_link(m: re.Match[str]) -> str:
        label = html.escape(m.group(1))
        url = html.escape(m.group(2), quote=True)
        attrs = ' target="_blank" rel="noopener noreferrer"' if url.startswith("http") else ""
        return hold(f'<a href="{url}"{attrs}>{label}</a>')

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, text)

    # 3. Escape remaining HTML
    text = html.escape(text)

    # 4. Bold and italic
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", text)

    # 5. Citation references [n] -> anchor jump to that tab's source item
    def repl_cite(m: re.Match[str]) -> str:
        num = m.group(1)
        return f'<a class="cite-ref" href="#src-{tab_id}-{num}" title="출처 [{num}] 보기">[{num}]</a>'

    text = re.sub(r"\[(\d{1,3})\]", repl_cite, text)

    # 6. Highlight '정보 미확인' subtly in tables
    if in_table:
        if text.strip() == "정보 미확인":
            text = '<span class="badge-unconfirmed">정보 미확인</span>'
        else:
            text = text.replace("정보 미확인", '<span class="text-unconfirmed">정보 미확인</span>')

    # 7. Restore placeholders
    for idx, fragment in enumerate(placeholders):
        text = text.replace(f"\x00PH{idx}\x00", fragment)

    return text


def render_source_line(line: str, tab_id: str) -> str | None:
    m = re.match(r"^\[(\d{1,3})\]\s+(https?://\S+)(.*)$", line.strip())
    if not m:
        return None
    num, url, rest = m.group(1), m.group(2), m.group(3).strip()
    rest = re.sub(r"^[—–-]\s*", "", rest)
    safe_url = html.escape(url, quote=True)
    safe_rest = html.escape(rest) if rest else safe_url
    return (
        f'<li id="src-{tab_id}-{num}" class="source-item">'
        f'<span class="source-num">[{num}]</span> '
        f'<a href="{safe_url}" target="_blank" rel="noopener noreferrer">{safe_rest}</a>'
        f'<span class="source-url">{safe_url}</span>'
        f"</li>"
    )


def split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def is_table_separator(line: str) -> bool:
    cells = split_table_row(line)
    if not cells:
        return False
    return all(bool(re.match(r"^:?-{2,}:?$", c)) for c in cells)


def extract_region_code(raw_cell: str) -> str:
    plain = re.sub(r"[*_`]", "", raw_cell).strip().upper()
    for code in ("KR", "US", "EU", "UK", "LATAM", "SEA", "MENA", "GLOBAL"):
        if plain.startswith(code):
            return code
    return "OTHER"


def extract_stage_code(raw_cell: str) -> str:
    plain = re.sub(r"[*_`]", "", raw_cell).strip()
    if "공개 예정" in plain:
        return "공개 예정"
    if "시행 전" in plain:
        return "시행 전"
    return "최근 시행"


def render_stage_badge(cell_html: str, stage_code: str) -> str:
    cls_map = {
        "공개 예정": "stage-upcoming",
        "시행 전": "stage-pre",
        "최근 시행": "stage-enforced",
    }
    cls = cls_map.get(stage_code, "stage-enforced")
    return f'<span class="stage-pill {cls}">{stage_code}</span><div class="stage-detail">{cell_html}</div>'


def render_reg_filter_bar(row_count: int) -> str:
    regions = ["전체", "KR", "US", "EU", "UK", "LATAM", "SEA", "MENA"]
    stages = ["전체", "공개 예정", "시행 전", "최근 시행"]
    companies = [
        ("all", "전체 5사"),
        ("4", "Apple"),
        ("5", "Google"),
        ("6", "Xiaomi"),
        ("7", "Huawei"),
        ("8", "Samsung"),
    ]
    reg_btns = "".join(
        f'<button type="button" class="filter-chip{" is-active" if r == "전체" else ""}" '
        f'data-filter-region="{r}">{r}</button>'
        for r in regions
    )
    stage_btns = "".join(
        f'<button type="button" class="filter-chip{" is-active" if s == "전체" else ""}" '
        f'data-filter-stage="{s}">{s}</button>'
        for s in stages
    )
    comp_btns = "".join(
        f'<button type="button" class="filter-chip{" is-active" if c[0] == "all" else ""}" '
        f'data-focus-company="{c[0]}">{c[1]}</button>'
        for c in companies
    )
    return f"""
<div class="filter-panel" id="reg-filter-panel">
  <div class="filter-row">
    <span class="filter-label">권역</span>
    <div class="filter-chips">{reg_btns}</div>
  </div>
  <div class="filter-row">
    <span class="filter-label">단계</span>
    <div class="filter-chips">{stage_btns}</div>
  </div>
  <div class="filter-row">
    <span class="filter-label">회사 집중</span>
    <div class="filter-chips">{comp_btns}</div>
    <span class="filter-count" id="reg-row-count">표시 중: {row_count} / {row_count}건</span>
  </div>
</div>
"""


def extract_tracker_region(raw_cell: str) -> str:
    plain = re.sub(r"[*_`]", "", raw_cell).strip().upper()
    for code in ("US", "EU", "UK", "LATAM", "APAC", "KR", "SEA", "MENA", "GLOBAL"):
        if plain.startswith(code):
            return code
    return "OTHER"


def extract_tracker_stage(raw_cell: str) -> str:
    plain = re.sub(r"[*_`]", "", raw_cell).strip()
    if "시행 중" in plain:
        return "시행 중"
    if "시행 임박" in plain or "제정" in plain:
        return "시행 임박·제정"
    return "입법·제안"


def extract_tracker_impact(raw_cell: str) -> tuple[str, str]:
    plain = re.sub(r"[*_`]", "", raw_cell).strip()
    if "제조사" in plain or "OS" in plain or "앱스토어" in plain:
        return "oem", "제조사·OS·앱스토어"
    if "앱·서비스" in plain or "AI" in plain:
        return "service", "앱·서비스·AI"
    return "indirect", "간접·모니터링"


def render_tracker_filter_bar(rows: list[list[str]]) -> str:
    total = len(rows)
    oem_cnt = sum(1 for r in rows if extract_tracker_impact(r[4])[0] == "oem")
    svc_cnt = sum(1 for r in rows if extract_tracker_impact(r[4])[0] == "service")
    ind_cnt = sum(1 for r in rows if extract_tracker_impact(r[4])[0] == "indirect")
    direct_cnt = oem_cnt + svc_cnt

    impacts = [
        ("all", f"전체 ({total})"),
        ("direct", f"삼성 직접 대응 ({direct_cnt})"),
        ("oem", f"제조사·OS·앱스토어 ({oem_cnt})"),
        ("service", f"앱·서비스·AI ({svc_cnt})"),
        ("indirect", f"간접·모니터링 ({ind_cnt})"),
    ]
    regions = ["전체", "US", "EU", "UK", "LATAM", "APAC", "KR", "SEA", "GLOBAL"]
    stages = ["전체", "시행 중", "시행 임박·제정", "입법·제안"]

    impact_btns = "".join(
        f'<button type="button" class="filter-chip{" is-active" if k == "all" else ""}" '
        f'data-tracker-impact="{k}">{lbl}</button>'
        for k, lbl in impacts
    )
    reg_btns = "".join(
        f'<button type="button" class="filter-chip{" is-active" if r == "전체" else ""}" '
        f'data-tracker-region="{r}">{r}</button>'
        for r in regions
    )
    stage_btns = "".join(
        f'<button type="button" class="filter-chip{" is-active" if s == "전체" else ""}" '
        f'data-tracker-stage="{s}">{s}</button>'
        for s in stages
    )
    return f"""
<div class="filter-panel" id="tracker-filter-panel">
  <div class="filter-row">
    <span class="filter-label">삼성 대응</span>
    <div class="filter-chips">{impact_btns}</div>
  </div>
  <div class="filter-row">
    <span class="filter-label">권역</span>
    <div class="filter-chips">{reg_btns}</div>
  </div>
  <div class="filter-row">
    <span class="filter-label">단계</span>
    <div class="filter-chips">{stage_btns}</div>
    <span class="filter-count" id="tracker-row-count">표시 중: {total} / {total}건</span>
  </div>
</div>
"""


def markdown_to_html(
    md_text: str,
    tab_id: str,
    enable_reg_filter: bool = False,
    enable_tracker_filter: bool = False,
) -> tuple[str, dict[str, int]]:
    """Convert a markdown document to structured HTML and return stats."""
    lines = md_text.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)
    in_sources = False
    stats = {"reg_rows": 0, "sources": 0}
    check_idx = 0

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Blank line
        if not stripped:
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines: list[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # closing fence
            code_body = html.escape("\n".join(code_lines))
            lang_attr = f' class="lang-{html.escape(lang)}"' if lang else ""
            out.append(f"<pre><code{lang_attr}>{code_body}</code></pre>")
            continue

        # Horizontal rule
        if re.match(r"^-{3,}$", stripped):
            out.append('<hr class="section-divider" />')
            i += 1
            continue

        # Headings
        hm = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if hm:
            level = len(hm.group(1))
            raw_title = hm.group(2).strip()
            if level == 3 and raw_title.lower() == "sources":
                in_sources = True
            elif level <= 2:
                in_sources = False
            hid = f"{tab_id}-{slugify(raw_title)}"
            rendered_title = render_inline(raw_title, tab_id)
            out.append(f'<h{level} id="{hid}" class="md-h{level}">{rendered_title}</h{level}>')
            i += 1
            continue

        # Sources list block
        if in_sources and re.match(r"^\[\d{1,3}\]\s+https?://", stripped):
            src_items: list[str] = []
            while i < n:
                s_line = lines[i].strip()
                if not s_line:
                    i += 1
                    continue
                item_html = render_source_line(s_line, tab_id)
                if item_html:
                    src_items.append(item_html)
                    stats["sources"] += 1
                    i += 1
                else:
                    break
            out.append('<ol class="sources-list">' + "".join(src_items) + "</ol>")
            continue

        # Blockquote
        if stripped.startswith(">"):
            bq_lines: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                bq_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            bq_html = "<br />".join(render_inline(bl, tab_id) for bl in bq_lines if bl)
            out.append(f'<blockquote class="callout">{bq_html}</blockquote>')
            continue

        # Pipe table
        if "|" in stripped and i + 1 < n and is_table_separator(lines[i + 1]):
            headers = split_table_row(lines[i])
            i += 2
            rows: list[list[str]] = []
            while i < n and "|" in lines[i].strip() and not lines[i].strip().startswith("#"):
                row_cells = split_table_row(lines[i])
                if len(row_cells) < len(headers):
                    row_cells.extend([""] * (len(headers) - len(row_cells)))
                rows.append(row_cells[: len(headers)])
                i += 1

            is_reg_matrix = (
                enable_reg_filter
                and len(headers) == 10
                and "권역" in headers[0]
                and "Apple" in headers[4]
            )
            is_tracker_table = (
                enable_tracker_filter
                and len(headers) == 7
                and "권역" in headers[0]
                and "삼성 영향" in headers[4]
            )
            if is_reg_matrix:
                stats["reg_rows"] = len(rows)
                out.append(render_reg_filter_bar(len(rows)))
            elif is_tracker_table:
                stats["tracker_rows"] = len(rows)
                out.append(render_tracker_filter_bar(rows))

            if is_reg_matrix:
                table_cls = "data-table reg-matrix-table"
                table_attr = ' id="reg-matrix-table" data-reg-table="true"'
            elif is_tracker_table:
                table_cls = "data-table tracker-table"
                table_attr = ' id="global-tracker-table" data-tracker-table="true"'
            else:
                table_cls = "data-table"
                table_attr = ""

            thead_cells = []
            for col_idx, h_cell in enumerate(headers):
                col_attr = f' data-col-idx="{col_idx}"'
                thead_cells.append(f"<th{col_attr}>{render_inline(h_cell, tab_id)}</th>")
            thead = "<thead><tr>" + "".join(thead_cells) + "</tr></thead>"

            tbody_rows = []
            for row in rows:
                tr_attrs = ""
                if is_reg_matrix:
                    reg_code = extract_region_code(row[0])
                    stage_code = extract_stage_code(row[2])
                    tr_attrs = f' data-region="{reg_code}" data-stage="{stage_code}"'
                elif is_tracker_table:
                    t_reg = extract_tracker_region(row[0])
                    t_stage = extract_tracker_stage(row[3])
                    t_imp_key, _ = extract_tracker_impact(row[4])
                    tr_attrs = (
                        f' class="impact-row-{t_imp_key}" '
                        f'data-t-region="{t_reg}" data-t-stage="{t_stage}" data-t-impact="{t_imp_key}"'
                    )
                tds = []
                for col_idx, cell in enumerate(row):
                    cell_html = render_inline(cell, tab_id, in_table=True)
                    if is_reg_matrix and col_idx == 2:
                        cell_html = render_stage_badge(cell_html, extract_stage_code(cell))
                    elif is_tracker_table and col_idx == 3:
                        t_stage_lbl = extract_tracker_stage(cell)
                        stage_cls = (
                            "stage-enforced"
                            if t_stage_lbl == "시행 중"
                            else ("stage-pre" if t_stage_lbl == "시행 임박·제정" else "stage-upcoming")
                        )
                        cell_html = f'<span class="stage-pill {stage_cls}">{t_stage_lbl}</span><div class="stage-detail">{cell_html}</div>'
                    elif is_tracker_table and col_idx == 4:
                        imp_key, imp_lbl = extract_tracker_impact(cell)
                        cell_html = f'<span class="impact-pill impact-{imp_key}">{imp_lbl}</span>'
                    col_attr = f' data-col-idx="{col_idx}"'
                    tds.append(f"<td{col_attr}>{cell_html}</td>")
                tbody_rows.append(f"<tr{tr_attrs}>" + "".join(tds) + "</tr>")
            tbody = "<tbody>" + "".join(tbody_rows) + "</tbody>"
            out.append(f'<div class="table-wrap"><table class="{table_cls}"{table_attr}>{thead}{tbody}</table></div>')
            continue

        # Unordered list / checklist
        if re.match(r"^[-*]\s+", stripped):
            items: list[str] = []
            is_checklist = False
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                raw_item = re.sub(r"^[-*]\s+", "", lines[i].strip())
                cm = re.match(r"^\[([ xX])\]\s+(.+)$", raw_item)
                if cm:
                    is_checklist = True
                    checked = " checked" if cm.group(1).lower() == "x" else ""
                    cid = f"chk-{tab_id}-{check_idx}"
                    check_idx += 1
                    items.append(
                        f'<li class="check-item"><label>'
                        f'<input type="checkbox" data-check-id="{cid}"{checked} />'
                        f'<span>{render_inline(cm.group(2), tab_id)}</span>'
                        f"</label></li>"
                    )
                else:
                    items.append(f"<li>{render_inline(raw_item, tab_id)}</li>")
                i += 1
            ul_cls = "checklist" if is_checklist else "md-list"
            out.append(f'<ul class="{ul_cls}">' + "".join(items) + "</ul>")
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                raw_item = re.sub(r"^\d+\.\s+", "", lines[i].strip())
                items.append(f"<li>{render_inline(raw_item, tab_id)}</li>")
                i += 1
            out.append('<ol class="md-ol">' + "".join(items) + "</ol>")
            continue

        # Paragraph
        para_lines: list[str] = []
        while (
            i < n
            and lines[i].strip()
            and not lines[i].strip().startswith(("#", ">", "```"))
            and not re.match(r"^-{3,}$", lines[i].strip())
            and not re.match(r"^[-*]\s+", lines[i].strip())
            and not re.match(r"^\d+\.\s+", lines[i].strip())
            and not ("|" in lines[i] and i + 1 < n and is_table_separator(lines[i + 1]))
        ):
            para_lines.append(lines[i].strip())
            i += 1
        out.append(f'<p class="md-p">{render_inline(" ".join(para_lines), tab_id)}</p>')

    return "\n".join(out), stats


def build_changelog_markdown(changelog_dir: Path) -> str:
    parts: list[str] = []
    index_path = changelog_dir / "CHANGELOG.md"
    if index_path.exists():
        parts.append(index_path.read_text(encoding="utf-8"))
    entries = sorted(
        (p for p in changelog_dir.glob("20*.md") if p.is_file()),
        key=lambda p: p.name,
        reverse=True,
    )
    for entry in entries[:5]:
        parts.append("\n---\n")
        parts.append(entry.read_text(encoding="utf-8"))
    return "\n".join(parts)


CSS_STYLES = """
:root {
  --bg-canvas: #ffffff;
  --bg-parchment: #f5f5f7;
  --bg-nav-dark: #000000;
  --ink-primary: #1d1d1f;
  --ink-secondary: #6e6e73;
  --ink-tertiary: #86868b;
  --border-hairline: #e0e0e0;
  --border-subtle: #d2d2d7;
  --accent-blue: #0066cc;
  --accent-blue-hover: #0055aa;
  --accent-focus: #0071e3;
  --accent-blue-soft: #eef5fc;
  --radius-card: 18px;
  --radius-pill: 9999px;
  --font-sans: -apple-system, BlinkMacSystemFont, "SF Pro Text", "SF Pro Display",
    "Apple SD Gothic Neo", "Pretendard", "Malgun Gothic", "Segoe UI", system-ui, sans-serif;
  --font-mono: ui-monospace, "SF Mono", SFMono-Regular, Menlo, Consolas, monospace;
}

*, *::before, *::after {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
  -webkit-font-smoothing: antialiased;
}

body {
  margin: 0;
  background: var(--bg-parchment);
  color: var(--ink-primary);
  font-family: var(--font-sans);
  font-size: 15px;
  line-height: 1.55;
  font-weight: 400;
}

/* Top Global Bar (44px, Pure Black) */
.global-nav {
  height: 44px;
  background: var(--bg-nav-dark);
  color: #f5f5f7;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  font-size: 12px;
  letter-spacing: -0.01em;
}

.global-nav-brand {
  display: flex;
  align-items: center;
  gap: 10px;
  font-weight: 600;
  color: #ffffff;
}

.global-nav-tag {
  font-size: 11px;
  font-weight: 400;
  color: #a1a1a6;
  border: 1px solid #333336;
  border-radius: var(--radius-pill);
  padding: 2px 9px;
}

.global-nav-meta {
  display: flex;
  align-items: center;
  gap: 16px;
  color: #a1a1a6;
  white-space: nowrap;
}

.global-nav-meta strong {
  color: #ffffff;
  font-weight: 600;
}

/* Sticky Frosted Sub-Nav (52px) */
.sub-nav {
  position: sticky;
  top: 0;
  z-index: 40;
  min-height: 52px;
  background: rgba(245, 245, 247, 0.84);
  backdrop-filter: saturate(180%) blur(20px);
  -webkit-backdrop-filter: saturate(180%) blur(20px);
  border-bottom: 1px solid var(--border-hairline);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding: 8px 24px;
  flex-wrap: wrap;
}

.tab-list {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
}

.tab-btn {
  appearance: none;
  border: 1px solid transparent;
  background: transparent;
  color: var(--ink-primary);
  font-family: inherit;
  font-size: 13px;
  font-weight: 400;
  padding: 7px 14px;
  border-radius: var(--radius-pill);
  cursor: pointer;
  transition: background-color 140ms ease, color 140ms ease, transform 100ms ease;
}

.tab-btn:hover {
  background: #e8e8ed;
}

.tab-btn:active {
  transform: scale(0.95);
}

.tab-btn.is-active {
  background: var(--accent-blue);
  color: #ffffff;
  font-weight: 600;
}

.tab-btn:focus-visible,
.filter-chip:focus-visible,
.search-input:focus-visible {
  outline: 2px solid var(--accent-focus);
  outline-offset: 2px;
}

.search-wrap {
  display: flex;
  align-items: center;
  gap: 8px;
}

.search-input {
  width: 240px;
  height: 34px;
  padding: 0 14px;
  border-radius: var(--radius-pill);
  border: 1px solid var(--border-subtle);
  background: var(--bg-canvas);
  color: var(--ink-primary);
  font-family: inherit;
  font-size: 13px;
}

.search-input::placeholder {
  color: var(--ink-tertiary);
}

.search-status {
  font-size: 12px;
  color: var(--ink-secondary);
  min-width: 64px;
}

/* Main Container */
.page-shell {
  max-width: 1440px;
  margin: 0 auto;
  padding: 28px 24px 64px;
}

/* Compact Updated Timestamp (Dashboard Top) */
.updated-meta {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 8px;
  flex-wrap: wrap;
  font-size: 12px;
  color: var(--ink-secondary);
  margin: -10px 0 10px;
}

.updated-meta strong {
  color: var(--ink-primary);
  font-weight: 600;
}

.updated-meta-sep {
  color: var(--border-subtle);
}

/* Content Card */
.doc-panel {
  display: none;
  background: var(--bg-canvas);
  border: 1px solid var(--border-hairline);
  border-radius: var(--radius-card);
  padding: 32px 36px 40px;
}

.doc-panel.is-active {
  display: block;
}

/* Typography */
.md-h1 {
  margin: 0 0 18px;
  font-size: 32px;
  line-height: 1.15;
  letter-spacing: -0.025em;
  font-weight: 600;
  color: var(--ink-primary);
}

.md-h2 {
  margin: 34px 0 14px;
  font-size: 22px;
  line-height: 1.25;
  letter-spacing: -0.02em;
  font-weight: 600;
  color: var(--ink-primary);
}

.md-h3 {
  margin: 24px 0 10px;
  font-size: 17px;
  line-height: 1.3;
  letter-spacing: -0.015em;
  font-weight: 600;
  color: var(--ink-primary);
}

.md-h4 {
  margin: 18px 0 8px;
  font-size: 15px;
  font-weight: 600;
  color: var(--ink-primary);
}

.md-p {
  margin: 0 0 12px;
  color: var(--ink-primary);
}

.section-divider {
  border: 0;
  border-top: 1px solid var(--border-hairline);
  margin: 28px 0;
}

.callout {
  margin: 14px 0 20px;
  padding: 14px 18px;
  background: var(--bg-parchment);
  border-left: 3px solid var(--accent-blue);
  border-radius: 0 12px 12px 0;
  font-size: 14px;
  color: var(--ink-primary);
}

.md-list, .md-ol {
  margin: 8px 0 16px;
  padding-left: 22px;
}

.md-list li, .md-ol li {
  margin-bottom: 8px;
}

.checklist {
  list-style: none;
  margin: 10px 0 18px;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.check-item label {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  padding: 10px 14px;
  background: var(--bg-parchment);
  border: 1px solid var(--border-hairline);
  border-radius: 12px;
  cursor: pointer;
}

.check-item input[type="checkbox"] {
  margin-top: 3px;
  accent-color: var(--accent-blue);
  width: 16px;
  height: 16px;
  flex-shrink: 0;
}

.check-item input[type="checkbox"]:checked + span {
  color: var(--ink-tertiary);
  text-decoration: line-through;
}

code {
  font-family: var(--font-mono);
  font-size: 0.88em;
  background: var(--bg-parchment);
  border: 1px solid var(--border-hairline);
  border-radius: 6px;
  padding: 1px 5px;
}

pre {
  background: var(--bg-parchment);
  border: 1px solid var(--border-hairline);
  border-radius: 12px;
  padding: 14px 16px;
  overflow-x: auto;
  font-size: 13px;
}

pre code {
  border: 0;
  padding: 0;
  background: transparent;
}

a {
  color: var(--accent-blue);
  text-decoration: none;
}

a:hover {
  text-decoration: underline;
}

.cite-ref {
  font-size: 11px;
  font-weight: 600;
  color: var(--accent-blue);
  padding: 0 1px;
  vertical-align: super;
  line-height: 1;
}

/* Interactive Filter Panel */
.filter-panel {
  background: var(--bg-parchment);
  border: 1px solid var(--border-hairline);
  border-radius: 14px;
  padding: 14px 16px;
  margin: 14px 0 16px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.filter-row {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.filter-label {
  font-size: 12px;
  font-weight: 600;
  color: var(--ink-secondary);
  min-width: 58px;
}

.filter-chips {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
}

.filter-chip {
  appearance: none;
  border: 1px solid var(--border-subtle);
  background: var(--bg-canvas);
  color: var(--ink-primary);
  font-family: inherit;
  font-size: 12px;
  font-weight: 400;
  padding: 5px 12px;
  border-radius: var(--radius-pill);
  cursor: pointer;
  transition: background-color 140ms ease, color 140ms ease, border-color 140ms ease, transform 100ms ease;
}

.filter-chip:hover {
  border-color: var(--accent-blue);
  color: var(--accent-blue);
}

.filter-chip:active {
  transform: scale(0.95);
}

.filter-chip.is-active {
  background: var(--accent-blue);
  border-color: var(--accent-blue);
  color: #ffffff;
  font-weight: 600;
}

.filter-count {
  margin-left: auto;
  font-size: 12px;
  font-weight: 600;
  color: var(--ink-secondary);
}

/* Tables */
.table-wrap {
  width: 100%;
  overflow-x: auto;
  margin: 14px 0 24px;
  border: 1px solid var(--border-hairline);
  border-radius: 14px;
  background: var(--bg-canvas);
}

.data-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
  line-height: 1.5;
  text-align: left;
}

.data-table th {
  position: sticky;
  top: 0;
  background: var(--bg-parchment);
  color: var(--ink-primary);
  font-weight: 600;
  padding: 11px 12px;
  border-bottom: 1px solid var(--border-hairline);
  white-space: nowrap;
}

.data-table td {
  padding: 11px 12px;
  border-bottom: 1px solid var(--border-hairline);
  vertical-align: top;
}

.data-table tbody tr:last-child td {
  border-bottom: 0;
}

.data-table tbody tr:hover td {
  background: #fafafa;
}

.reg-matrix-table th:nth-child(1),
.reg-matrix-table td:nth-child(1) {
  min-width: 82px;
  white-space: nowrap;
}

.reg-matrix-table th:nth-child(2),
.reg-matrix-table td:nth-child(2) {
  min-width: 155px;
}

.reg-matrix-table th:nth-child(3),
.reg-matrix-table td:nth-child(3) {
  min-width: 130px;
}

.reg-matrix-table th:nth-child(4),
.reg-matrix-table td:nth-child(4) {
  min-width: 220px;
}

.reg-matrix-table th:nth-child(5),
.reg-matrix-table td:nth-child(5),
.reg-matrix-table th:nth-child(6),
.reg-matrix-table td:nth-child(6),
.reg-matrix-table th:nth-child(7),
.reg-matrix-table td:nth-child(7),
.reg-matrix-table th:nth-child(8),
.reg-matrix-table td:nth-child(8),
.reg-matrix-table th:nth-child(9),
.reg-matrix-table td:nth-child(9) {
  min-width: 138px;
}

.reg-matrix-table .col-dimmed {
  opacity: 0.28;
}

.reg-matrix-table .col-focused {
  background: var(--accent-blue-soft);
}

/* Global Regulation Tracker Samsung Highlights */
.tracker-table tr.impact-row-oem td:first-child {
  box-shadow: inset 4px 0 0 var(--accent-blue);
}

.tracker-table tr.impact-row-oem td {
  background: #f5f9ff;
}

.tracker-table tr.impact-row-oem:hover td {
  background: #ebf3fe;
}

.tracker-table tr.impact-row-service td:first-child {
  box-shadow: inset 4px 0 0 var(--ink-primary);
}

.tracker-table tr.impact-row-service td {
  background: #fbfbfc;
}

.impact-pill {
  display: inline-block;
  font-size: 11px;
  font-weight: 600;
  padding: 3px 10px;
  border-radius: var(--radius-pill);
  white-space: nowrap;
}

.impact-oem {
  background: var(--accent-blue);
  color: #ffffff;
}

.impact-service {
  background: var(--ink-primary);
  color: #ffffff;
}

.impact-indirect {
  background: var(--bg-parchment);
  color: var(--ink-secondary);
  border: 1px solid var(--border-subtle);
}

/* Tracker Section 1 Highlight Tables (1.1 OEM / 1.2 Service / 1.3 Indirect) */
[data-panel="tracker"] h3[id*="11-최우선"] {
  color: var(--accent-blue);
}

[data-panel="tracker"] h3[id*="11-최우선"] + .table-wrap {
  border-color: #b7d7f7;
  border-top: 3px solid var(--accent-blue);
}

[data-panel="tracker"] h3[id*="11-최우선"] + .table-wrap th {
  background: var(--accent-blue-soft);
  color: var(--ink-primary);
}

[data-panel="tracker"] h3[id*="12-우선"] + .table-wrap {
  border-top: 3px solid var(--ink-primary);
}

[data-panel="tracker"] h3[id*="11-최우선"] + .table-wrap td:nth-child(4),
[data-panel="tracker"] h3[id*="12-우선"] + .table-wrap td:nth-child(4),
[data-panel="tracker"] h3[id*="13-간접"] + .table-wrap td:nth-child(4) {
  min-width: 240px;
}

[data-panel="tracker"] h3[id*="11-최우선"] + .table-wrap td:nth-child(5),
[data-panel="tracker"] h3[id*="12-우선"] + .table-wrap td:nth-child(5),
[data-panel="tracker"] h3[id*="13-간접"] + .table-wrap td:nth-child(5) {
  min-width: 240px;
  font-weight: 400;
  background: #fafafa;
}

[data-panel="tracker"] h3[id*="11-최우선"] + .table-wrap td:nth-child(5) {
  background: #f5f9ff;
}

/* Badges */
.stage-pill {
  display: inline-block;
  font-size: 11px;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: var(--radius-pill);
  margin-bottom: 5px;
  border: 1px solid var(--border-hairline);
}

.stage-upcoming {
  background: var(--bg-parchment);
  color: var(--ink-primary);
  border-color: var(--border-subtle);
}

.stage-pre {
  background: var(--accent-blue-soft);
  color: var(--accent-blue);
  border-color: #b7d7f7;
}

.stage-enforced {
  background: #1d1d1f;
  color: #ffffff;
  border-color: #1d1d1f;
}

.stage-detail {
  font-size: 12px;
  color: var(--ink-secondary);
}

.badge-unconfirmed {
  display: inline-block;
  font-size: 11px;
  color: var(--ink-tertiary);
  background: var(--bg-parchment);
  border: 1px solid var(--border-hairline);
  border-radius: var(--radius-pill);
  padding: 2px 9px;
  white-space: nowrap;
}

.text-unconfirmed {
  color: var(--ink-secondary);
  font-style: italic;
}

/* Sources List */
.sources-list {
  list-style: none;
  margin: 10px 0 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.source-item {
  font-size: 13px;
  padding: 8px 12px;
  border-radius: 10px;
  border: 1px solid var(--border-hairline);
  background: var(--bg-parchment);
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  align-items: baseline;
  scroll-margin-top: 72px;
}

.source-item:target {
  border-color: var(--accent-blue);
  background: var(--accent-blue-soft);
}

.source-num {
  font-weight: 600;
  color: var(--ink-primary);
  font-family: var(--font-mono);
  font-size: 12px;
}

.source-url {
  width: 100%;
  font-size: 11px;
  font-family: var(--font-mono);
  color: var(--ink-tertiary);
  word-break: break-all;
}

.is-hidden {
  display: none !important;
}

.page-footer {
  margin-top: 28px;
  text-align: center;
  font-size: 12px;
  color: var(--ink-tertiary);
}

@media (max-width: 960px) {
  .kpi-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
  .doc-panel {
    padding: 20px 18px 28px;
  }
  .global-nav-meta {
    display: none;
  }
  .search-input {
    width: 180px;
  }
}

@media print {
  .global-nav, .sub-nav, .filter-panel {
    display: none !important;
  }
  body {
    background: #ffffff;
  }
  .page-shell {
    padding: 0;
  }
  .doc-panel {
    border: 0;
    padding: 0;
  }
}
"""

JS_SCRIPT = """
(function () {
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.tab-btn'));
  var panels = Array.prototype.slice.call(document.querySelectorAll('.doc-panel'));
  var searchInput = document.getElementById('global-search');
  var searchStatus = document.getElementById('search-status');

  function activateTab(tabId, pushHash) {
    tabs.forEach(function (btn) {
      var active = btn.getAttribute('data-tab') === tabId;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-selected', active ? 'true' : 'false');
    });
    panels.forEach(function (panel) {
      panel.classList.toggle('is-active', panel.getAttribute('data-panel') === tabId);
    });
    if (pushHash && window.history && window.history.replaceState) {
      window.history.replaceState(null, '', '#tab-' + tabId);
    }
    applySearch();
  }

  tabs.forEach(function (btn) {
    btn.addEventListener('click', function () {
      activateTab(btn.getAttribute('data-tab'), true);
    });
  });

  // Support deep links (#tab-xxx or #src-xxx-n)
  function handleInitialHash() {
    var h = window.location.hash || '';
    if (h.indexOf('#tab-') === 0) {
      var id = h.slice(5);
      if (document.querySelector('[data-panel="' + id + '"]')) {
        activateTab(id, false);
      }
    } else if (h.indexOf('#src-') === 0) {
      var parts = h.slice(5).split('-');
      if (parts.length >= 2 && document.querySelector('[data-panel="' + parts[0] + '"]')) {
        activateTab(parts[0], false);
      }
    }
  }
  handleInitialHash();

  // Regulation table interactive filters
  var regTable = document.getElementById('reg-matrix-table');
  var activeRegion = '전체';
  var activeStage = '전체';
  var focusedCompany = 'all';

  function updateRegTable() {
    if (!regTable) return;
    var query = (searchInput && searchInput.value || '').trim().toLowerCase();
    var rows = Array.prototype.slice.call(regTable.querySelectorAll('tbody tr'));
    var visible = 0;

    rows.forEach(function (tr) {
      var rMatch = activeRegion === '전체' || tr.getAttribute('data-region') === activeRegion;
      var sMatch = activeStage === '전체' || tr.getAttribute('data-stage') === activeStage;
      var qMatch = !query || tr.textContent.toLowerCase().indexOf(query) !== -1;
      var show = rMatch && sMatch && qMatch;
      tr.classList.toggle('is-hidden', !show);
      if (show) visible += 1;
    });

    var countEl = document.getElementById('reg-row-count');
    if (countEl) {
      countEl.textContent = '표시 중: ' + visible + ' / ' + rows.length + '건';
    }

    // Company column focus
    var companyCols = ['4', '5', '6', '7', '8'];
    companyCols.forEach(function (colIdx) {
      var cells = regTable.querySelectorAll('[data-col-idx="' + colIdx + '"]');
      Array.prototype.forEach.call(cells, function (cell) {
        cell.classList.toggle('col-focused', focusedCompany !== 'all' && colIdx === focusedCompany);
        cell.classList.toggle('col-dimmed', focusedCompany !== 'all' && colIdx !== focusedCompany);
      });
    });
  }

  Array.prototype.forEach.call(document.querySelectorAll('[data-filter-region]'), function (btn) {
    btn.addEventListener('click', function () {
      activeRegion = btn.getAttribute('data-filter-region');
      Array.prototype.forEach.call(document.querySelectorAll('[data-filter-region]'), function (b) {
        b.classList.toggle('is-active', b === btn);
      });
      updateRegTable();
    });
  });

  Array.prototype.forEach.call(document.querySelectorAll('[data-filter-stage]'), function (btn) {
    btn.addEventListener('click', function () {
      activeStage = btn.getAttribute('data-filter-stage');
      Array.prototype.forEach.call(document.querySelectorAll('[data-filter-stage]'), function (b) {
        b.classList.toggle('is-active', b === btn);
      });
      updateRegTable();
    });
  });

  Array.prototype.forEach.call(document.querySelectorAll('[data-focus-company]'), function (btn) {
    btn.addEventListener('click', function () {
      focusedCompany = btn.getAttribute('data-focus-company');
      Array.prototype.forEach.call(document.querySelectorAll('[data-focus-company]'), function (b) {
        b.classList.toggle('is-active', b === btn);
      });
      updateRegTable();
    });
  });

  // Source site table filters (Methodology tab)
  var srcTable = document.getElementById('source-registry-table');
  var activeComp = '전체';
  var activeCadence = '전체';

  function updateSourceTable() {
    if (!srcTable) return;
    var query = (searchInput && searchInput.value || '').trim().toLowerCase();
    var rows = Array.prototype.slice.call(srcTable.querySelectorAll('tbody tr'));
    var visible = 0;

    rows.forEach(function (tr) {
      var cMatch = activeComp === '전체' || tr.getAttribute('data-competitor') === activeComp;
      var dMatch = activeCadence === '전체' || tr.getAttribute('data-cadence') === activeCadence;
      var qMatch = !query || tr.textContent.toLowerCase().indexOf(query) !== -1;
      var show = cMatch && dMatch && qMatch;
      tr.classList.toggle('is-hidden', !show);
      if (show) visible += 1;
    });

    var countEl = document.getElementById('src-row-count');
    if (countEl) {
      countEl.textContent = '표시 중: ' + visible + ' / ' + rows.length + '건';
    }
  }

  Array.prototype.forEach.call(document.querySelectorAll('[data-filter-comp]'), function (btn) {
    btn.addEventListener('click', function () {
      activeComp = btn.getAttribute('data-filter-comp');
      Array.prototype.forEach.call(document.querySelectorAll('[data-filter-comp]'), function (b) {
        b.classList.toggle('is-active', b === btn);
      });
      updateSourceTable();
    });
  });

  Array.prototype.forEach.call(document.querySelectorAll('[data-filter-cadence]'), function (btn) {
    btn.addEventListener('click', function () {
      activeCadence = btn.getAttribute('data-filter-cadence');
      Array.prototype.forEach.call(document.querySelectorAll('[data-filter-cadence]'), function (b) {
        b.classList.toggle('is-active', b === btn);
      });
      updateSourceTable();
    });
  });

  // Global regulation tracker filters (Tracker tab)
  var trackerTable = document.getElementById('global-tracker-table');
  var activeTImpact = 'all';
  var activeTRegion = '전체';
  var activeTStage = '전체';

  function updateTrackerTable() {
    if (!trackerTable) return;
    var query = (searchInput && searchInput.value || '').trim().toLowerCase();
    var rows = Array.prototype.slice.call(trackerTable.querySelectorAll('tbody tr'));
    var visible = 0;

    rows.forEach(function (tr) {
      var imp = tr.getAttribute('data-t-impact');
      var iMatch = activeTImpact === 'all' ||
        (activeTImpact === 'direct' && (imp === 'oem' || imp === 'service')) ||
        imp === activeTImpact;
      var rMatch = activeTRegion === '전체' || tr.getAttribute('data-t-region') === activeTRegion;
      var sMatch = activeTStage === '전체' || tr.getAttribute('data-t-stage') === activeTStage;
      var qMatch = !query || tr.textContent.toLowerCase().indexOf(query) !== -1;
      var show = iMatch && rMatch && sMatch && qMatch;
      tr.classList.toggle('is-hidden', !show);
      if (show) visible += 1;
    });

    var countEl = document.getElementById('tracker-row-count');
    if (countEl) {
      countEl.textContent = '표시 중: ' + visible + ' / ' + rows.length + '건';
    }
  }

  Array.prototype.forEach.call(document.querySelectorAll('[data-tracker-impact]'), function (btn) {
    btn.addEventListener('click', function () {
      activeTImpact = btn.getAttribute('data-tracker-impact');
      Array.prototype.forEach.call(document.querySelectorAll('[data-tracker-impact]'), function (b) {
        b.classList.toggle('is-active', b === btn);
      });
      updateTrackerTable();
    });
  });

  Array.prototype.forEach.call(document.querySelectorAll('[data-tracker-region]'), function (btn) {
    btn.addEventListener('click', function () {
      activeTRegion = btn.getAttribute('data-tracker-region');
      Array.prototype.forEach.call(document.querySelectorAll('[data-tracker-region]'), function (b) {
        b.classList.toggle('is-active', b === btn);
      });
      updateTrackerTable();
    });
  });

  Array.prototype.forEach.call(document.querySelectorAll('[data-tracker-stage]'), function (btn) {
    btn.addEventListener('click', function () {
      activeTStage = btn.getAttribute('data-tracker-stage');
      Array.prototype.forEach.call(document.querySelectorAll('[data-tracker-stage]'), function (b) {
        b.classList.toggle('is-active', b === btn);
      });
      updateTrackerTable();
    });
  });

  // Search filter across tables in active panel
  function applySearch() {
    var query = (searchInput && searchInput.value || '').trim().toLowerCase();
    var activePanel = document.querySelector('.doc-panel.is-active');
    if (!activePanel) return;

    var panelId = activePanel.getAttribute('data-panel');
    if (panelId === 'dashboard') {
      updateRegTable();
    } else if (panelId === 'tracker') {
      updateTrackerTable();
    } else if (panelId === 'methodology') {
      updateSourceTable();
    }

    var otherRows = Array.prototype.slice.call(
      activePanel.querySelectorAll('table:not(#reg-matrix-table):not(#global-tracker-table):not(#source-registry-table) tbody tr')
    );
    otherRows.forEach(function (tr) {
      var show = !query || tr.textContent.toLowerCase().indexOf(query) !== -1;
      tr.classList.toggle('is-hidden', !show);
    });

    if (searchStatus) {
      if (!query) {
        searchStatus.textContent = '';
      } else {
        var visibleAll = activePanel.querySelectorAll('tbody tr:not(.is-hidden)').length;
        searchStatus.textContent = '표 행 ' + visibleAll + '건';
      }
    }
  }

  if (searchInput) {
    searchInput.addEventListener('input', applySearch);
    searchInput.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        searchInput.value = '';
        applySearch();
      }
    });
  }

  // Persist executive checklist ticks in localStorage
  Array.prototype.forEach.call(document.querySelectorAll('input[data-check-id]'), function (cb) {
    var key = 'mx-fe-' + cb.getAttribute('data-check-id');
    try {
      var saved = window.localStorage.getItem(key);
      if (saved === '1') cb.checked = true;
      cb.addEventListener('change', function () {
        window.localStorage.setItem(key, cb.checked ? '1' : '0');
      });
    } catch (e) {
      // Ignore storage restrictions
    }
  });
})();
"""


EXCLUDED_REPORT_SOURCE_IDS = {
    "samsung-kids-kr",
    "samsung-kids-us",
    "samsung-kids-uk",
    "samsung-smartthings-kr",
}

COMPETITOR_LABELS = {
    "regulator": "규제기관",
    "apple": "Apple",
    "google": "Google",
    "xiaomi": "Xiaomi",
    "huawei": "Huawei",
    "samsung": "Samsung",
    "journalism": "저널리즘",
}

SOURCE_TYPE_LABELS = {
    "regulator": "규제기관",
    "newsroom": "뉴스룸·보도자료",
    "appstore_age_policy": "앱스토어·연령 정책",
    "developer_docs": "개발자 문서",
    "policy_safety": "안전·프라이버시 정책",
    "product_family": "보호자·가족 제품",
    "family_service": "가족 서비스",
    "family_plan": "가족 요금제",
    "promotion": "프로모션·할인",
    "journalism": "전문 저널리즘",
    "ad_library": "광고 라이브러리",
}


def parse_registry_sources(registry_path: Path) -> list[dict[str, str]]:
    """Parse flat source items from sources/registry.yaml using stdlib only."""
    items: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    in_sources = False
    for raw_line in registry_path.read_text(encoding="utf-8").splitlines():
        if raw_line.strip() == "sources:":
            in_sources = True
            continue
        if not in_sources:
            continue
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if raw_line.startswith("  - "):
            if current:
                items.append(current)
            current = {}
            kv = stripped[2:].strip()
            if ":" in kv:
                k, v = kv.split(":", 1)
                current[k.strip()] = v.strip().strip('"').strip("'")
        elif raw_line.startswith("    ") and current is not None and ":" in stripped:
            k, v = stripped.split(":", 1)
            current[k.strip()] = v.strip().strip('"').strip("'")
    if current:
        items.append(current)
    return items


def build_methodology_html(project_root: Path, contract: dict) -> str:
    registry_path = project_root / "sources" / "registry.yaml"
    verified_path = project_root / "sources" / "verified.json"

    all_sources = parse_registry_sources(registry_path)
    active_sources = [s for s in all_sources if s.get("id") not in EXCLUDED_REPORT_SOURCE_IDS]
    excluded_product_count = len(all_sources) - len(active_sources)

    verified = json.loads(verified_path.read_text(encoding="utf-8"))
    failures = verified.get("failures", [])
    excluded_cn_count = len(verified.get("excluded", []))

    daily_count = sum(1 for s in active_sources if s.get("cadence") == "daily")
    weekly_count = sum(1 for s in active_sources if s.get("cadence") == "weekly")

    # Counts by jurisdiction & competitor
    jur_order = ["KR", "US", "EU", "UK", "LATAM", "SEA", "MENA", "GLOBAL"]
    by_jur: dict[str, int] = {}
    by_comp: dict[str, int] = {}
    for s in active_sources:
        j = s.get("jurisdiction", "OTHER")
        c = s.get("competitor", "other")
        by_jur[j] = by_jur.get(j, 0) + 1
        by_comp[c] = by_comp.get(c, 0) + 1

    jur_summary = " · ".join(f"{j} {by_jur[j]}건" for j in jur_order if j in by_jur)
    comp_order = ["regulator", "apple", "google", "xiaomi", "huawei", "samsung", "journalism"]
    comp_summary = " · ".join(
        f"{COMPETITOR_LABELS.get(c, c)} {by_comp[c]}건" for c in comp_order if c in by_comp
    )

    cadence = contract.get("cadence", {})
    last_cutoff = contract.get("last_cutoff", "")
    kst_label = parse_utc_to_kst(last_cutoff)

    comp_chips = "".join(
        f'<button type="button" class="filter-chip{" is-active" if key == "전체" else ""}" '
        f'data-filter-comp="{key}">{label}</button>'
        for key, label in [
            ("전체", "전체"),
            ("regulator", "규제기관"),
            ("apple", "Apple"),
            ("google", "Google"),
            ("xiaomi", "Xiaomi"),
            ("huawei", "Huawei"),
            ("samsung", "Samsung"),
            ("journalism", "저널리즘"),
        ]
    )
    cadence_chips = "".join(
        f'<button type="button" class="filter-chip{" is-active" if key == "전체" else ""}" '
        f'data-filter-cadence="{key}">{label}</button>'
        for key, label in [
            ("전체", "전체"),
            ("daily", f"일간 Daily ({daily_count})"),
            ("weekly", f"주간 Weekly ({weekly_count})"),
        ]
    )

    source_rows_html = []
    for s in active_sources:
        comp_key = s.get("competitor", "")
        comp_lbl = COMPETITOR_LABELS.get(comp_key, comp_key)
        jur = s.get("jurisdiction", "")
        stype_lbl = SOURCE_TYPE_LABELS.get(s.get("source_type", ""), s.get("source_type", ""))
        cad = s.get("cadence", "weekly")
        cad_badge = (
            '<span class="stage-pill stage-pre">Daily</span>'
            if cad == "daily"
            else '<span class="stage-pill stage-upcoming">Weekly</span>'
        )
        title = html.escape(s.get("title", ""))
        notes = html.escape(s.get("notes", ""))
        url = html.escape(s.get("url", ""), quote=True)
        source_rows_html.append(
            f'<tr data-competitor="{html.escape(comp_key)}" data-cadence="{html.escape(cad)}">'
            f"<td><strong>{html.escape(comp_lbl)}</strong></td>"
            f"<td>{html.escape(jur)}</td>"
            f"<td>{html.escape(stype_lbl)}</td>"
            f"<td>{cad_badge}</td>"
            f'<td><strong>{title}</strong><div class="stage-detail">{notes}</div></td>'
            f'<td><a href="{url}" target="_blank" rel="noopener noreferrer">{url}</a></td>'
            f"</tr>"
        )

    failure_rows_html = []
    for f_item in failures:
        comp_lbl = COMPETITOR_LABELS.get(f_item.get("competitor", ""), f_item.get("competitor", ""))
        jur = html.escape(str(f_item.get("jurisdiction", "")))
        stype_lbl = html.escape(SOURCE_TYPE_LABELS.get(f_item.get("source_type", ""), f_item.get("source_type", "")))
        url = html.escape(str(f_item.get("url", "")), quote=True)
        status = html.escape(str(f_item.get("http_status", "-")))
        reason = html.escape(str(f_item.get("failure_reason", "")))
        failure_rows_html.append(
            f"<tr>"
            f"<td><strong>{html.escape(comp_lbl)}</strong></td>"
            f"<td>{jur}</td>"
            f"<td>{stype_lbl}</td>"
            f'<td><a href="{url}" target="_blank" rel="noopener noreferrer">{url}</a></td>'
            f"<td><code>HTTP {status}</code> · {reason}</td>"
            f"</tr>"
        )

    return f"""
<h1 id="methodology-title" class="md-h1">조사 방법·사이트</h1>

<h2 id="methodology-process" class="md-h2">1. 조사 및 검증 방법</h2>
<div class="table-wrap">
  <table class="data-table">
    <thead>
      <tr>
        <th style="min-width:160px;">구분</th>
        <th>적용 기준 및 운영 방식</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>수집 주기</strong></td>
        <td>
          <strong>일간 (Daily, 매일 {html.escape(str(cadence.get('newsroom_time_local', '09:00')))} KST)</strong>: 뉴스룸·보도자료 및 조기 감지 전문 매체 {daily_count}건 증분 수집<br />
          <strong>주간 (Weekly, 매주 월요일 {html.escape(str(cadence.get('digest_time_local', '09:00')))} KST)</strong>: 전체 조사 대상 사이트({len(active_sources)}건) 증분 수집 (누락 방지를 위해 직전 기준 시각 이전 {cadence.get('search_overlap_hours', 48)}시간 겹침 검색)
        </td>
      </tr>
      <tr>
        <td><strong>사전 도달 검증</strong></td>
        <td><code>scripts/verify_sources.py</code>로 실제 HTTP 요청(<code>curl</code>)을 수행해 <strong>HTTP 200 · 본문 500 bytes 초과 · 유효 제목 존재</strong>(JS 셸·차단 페이지 탈락)를 모두 통과한 사이트만 레지스트리에 등록</td>
      </tr>
      <tr>
        <td><strong>출처 권위 우선순위</strong></td>
        <td>① 규제기관 공식 법령·가이드라인·집행 보도자료 → ② 경쟁사·자사 공식 뉴스룸·정책·앱스토어 기준 → ③ 공식 제품·지원·개발자 문서 → ④ 전문 프라이버시·정책 저널리즘(교차 확인용)</td>
      </tr>
      <tr>
        <td><strong>수록·중요도 기준</strong></td>
        <td>공개 1차 원문을 직접 열람한 사실만 수록(로그인·페이월 우회, <code>robots.txt</code> 무시, 검색 스니펫 단독 수록 금지). 6개 차원(직접성·출처 권위·신규성·시장 영향·전략 관련성·확신도 0~3점) 중 <code>출처 권위 ≥ 2</code>, <code>시장 영향 + 전략 관련성 ≥ 3</code>, <code>확신도 ≥ 2</code> 충족 시 본문 반영</td>
      </tr>
      <tr>
        <td><strong>백업·갱신·무변경 규칙</strong></td>
        <td>신규 중요 이벤트 감지 시 수정 대상 문서를 <code>live/history/</code>에 먼저 백업한 뒤 영향받는 문서만 갱신하고 <code>변경이력</code>에 기록. 변경 0건이면 빈 커밋 없이 종료하며, 도달 실패 소스는 기준 시각(<code>cutoff</code>)을 전진시키지 않고 다음 실행에서 자동 재시도</td>
      </tr>
      <tr>
        <td><strong>기계 검증 게이트</strong></td>
        <td>매 실행 및 GitHub Enterprise 푸시·PR 시 <code>verify_registry.py</code>(중복·필수필드·제외 관할권) → <code>verify_watch_contract.py</code>(계약 일치) → <code>verify_citations.py</code>(본문 <code>[n]</code>과 출처 1:1 일치·제외 URL 차단) → <code>build_dashboard.py --check</code>(대시보드 동기화) 자동 통과 필수</td>
      </tr>
      <tr>
        <td><strong>조사 범위 및 제외</strong></td>
        <td><strong>주력</strong>: KR · US · EU · UK · LATAM / <strong>보조</strong>: SEA · MENA / <strong>글로벌</strong>: GLOBAL<br /><strong>제외</strong>: 중국(<code>CN</code>) 관할권 완전 배제(검증 제외 샘플 {excluded_cn_count}건) 및 보고서 범위 외 자사 서비스 배제</td>
      </tr>
      <tr>
        <td><strong>사이트 추가·제거 방법</strong></td>
        <td><code>sources/sites.csv</code>를 엑셀로 편집(행 추가 또는 <code>active</code>를 <code>N</code>으로 변경) 후 <code>python scripts/manage_sources.py sync</code> 실행, 또는 CLI 한 줄 명령(<code>manage_sources.py add / remove</code>)으로 도달 검증·레지스트리·워치 계약·대시보드를 일괄 갱신</td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="methodology-summary" class="md-h2">2. 조사 대상 사이트 요약</h2>
<div class="table-wrap">
  <table class="data-table">
    <thead>
      <tr>
        <th style="min-width:160px;">분류 기준</th>
        <th>집계 현황</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>전체 검증 현황</strong></td>
        <td>후보 검증 <strong>{verified.get('counts', {}).get('candidates_total', 0)}건</strong> → 활성 통과 <strong>{len(active_sources)}건</strong> / 접근 제한·재시도 대기 <strong>{len(failures)}건</strong> / CN 제외 <strong>{excluded_cn_count}건</strong></td>
      </tr>
      <tr>
        <td><strong>수집 주기별</strong></td>
        <td>일간(Daily, 뉴스룸·조기 감지 전문 매체) <strong>{daily_count}건</strong> · 주간(Weekly, 규제·정책·제품·프로모션·기타 저널리즘) <strong>{weekly_count}건</strong></td>
      </tr>
      <tr>
        <td><strong>대상(기관·회사)별</strong></td>
        <td>{html.escape(comp_summary)}</td>
      </tr>
      <tr>
        <td><strong>권역별</strong></td>
        <td>{html.escape(jur_summary)}</td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="methodology-sites" class="md-h2">3. 조사 대상 전체 사이트 목록 ({len(active_sources)}건)</h2>
<div class="filter-panel" id="source-filter-panel">
  <div class="filter-row">
    <span class="filter-label">대상</span>
    <div class="filter-chips">{comp_chips}</div>
  </div>
  <div class="filter-row">
    <span class="filter-label">주기</span>
    <div class="filter-chips">{cadence_chips}</div>
    <span class="filter-count" id="src-row-count">표시 중: {len(active_sources)} / {len(active_sources)}건</span>
  </div>
</div>
<div class="table-wrap">
  <table class="data-table" id="source-registry-table">
    <thead>
      <tr>
        <th style="min-width:90px;">대상</th>
        <th style="min-width:74px;">권역</th>
        <th style="min-width:120px;">유형</th>
        <th style="min-width:74px;">주기</th>
        <th style="min-width:260px;">사이트명 · 조사 용도</th>
        <th style="min-width:220px;">공식 URL</th>
      </tr>
    </thead>
    <tbody>
      {"".join(source_rows_html)}
    </tbody>
  </table>
</div>

<h2 id="methodology-failures" class="md-h2">4. 직접 접근 제한·재시도 대기 사이트 ({len(failures)}건)</h2>
<blockquote class="callout">직접 HTTP 요청 시 Cloudflare 차단(403)·JS SPA 렌더링 전용·경로 변경(404)·응답 타임아웃으로 자동 본문 추출이 제한된 사이트 목록이다. 실패는 "새 소식 없음"이 아니라 <strong>커버리지 미확인</strong>으로 관리하며 다음 실행에서 자동 재시도한다.</blockquote>
<div class="table-wrap">
  <table class="data-table">
    <thead>
      <tr>
        <th style="min-width:90px;">대상</th>
        <th style="min-width:74px;">권역</th>
        <th style="min-width:120px;">유형</th>
        <th style="min-width:220px;">URL</th>
        <th style="min-width:200px;">확인 상태 · 제한 사유</th>
      </tr>
    </thead>
    <tbody>
      {"".join(failure_rows_html)}
    </tbody>
  </table>
</div>

<hr class="section-divider" />

<h2 id="methodology-docinfo" class="md-h2">문서 정보</h2>
<ul class="md-list">
  <li><strong>원본 메타데이터</strong>: <code>sources/registry.yaml</code> · <code>sources/verified.json</code> · <code>watches/mx-family-experience.json</code>에서 자동 생성</li>
  <li><strong>최종 검증·갱신 시각 (UTC / KST)</strong>: <code>{html.escape(last_cutoff)}</code> / <code>{html.escape(kst_label)}</code></li>
  <li><strong>제외 원칙</strong>: 중국(<code>CN</code>) 관할권 및 보고서 범위 외 자사 서비스는 집계·본문 인용에서 완전 배제</li>
</ul>
"""


def build_html(project_root: Path) -> str:
    contract_path = project_root / "watches" / "mx-family-experience.json"
    contract = json.loads(contract_path.read_text(encoding="utf-8"))

    last_cutoff = contract.get("last_cutoff", "")
    kst_label = parse_utc_to_kst(last_cutoff)
    total_sources = contract.get("source_registry", {}).get("total_sources", 0)
    gaps_count = len(contract.get("coverage_state", {}).get("coverage_gaps", []))
    runs_count = len(contract.get("run_history", []))
    cadence = contract.get("cadence", {})
    cadence_label = (
        f"일간 {cadence.get('newsroom_time_local', '09:00')} 뉴스룸 · "
        f"주간 월 {cadence.get('digest_time_local', '09:00')} 전체"
    )

    tab_specs = [
        ("dashboard", "Executive Summary", project_root / "live" / "latest-status.md", True, False),
        ("regulatory", "경쟁사 규제대응 현황", project_root / "live" / "regulatory-matrix.md", False, False),
        ("tracker", "규제 트래커", project_root / "live" / "regulation-tracker.md", False, True),
        ("benchmark", "경쟁사 가족 서비스 BM", project_root / "live" / "service-benchmark.md", False, False),
        ("promotions", "경쟁사 마케팅 BM", project_root / "live" / "promotions-marketing.md", False, False),
    ]

    rendered_tabs: list[tuple[str, str, str]] = []
    reg_rows_count = 0

    for tab_id, tab_label, md_path, is_dash, is_tracker in tab_specs:
        if not md_path.exists():
            raise FileNotFoundError(f"Required markdown file not found: {md_path}")
        body_html, stats = markdown_to_html(
            md_path.read_text(encoding="utf-8"),
            tab_id,
            enable_reg_filter=is_dash,
            enable_tracker_filter=is_tracker,
        )
        if is_dash:
            reg_rows_count = stats["reg_rows"]
        rendered_tabs.append((tab_id, tab_label, body_html))

    changelog_md = build_changelog_markdown(project_root / "changelog")
    changelog_html, _ = markdown_to_html(changelog_md, "changelog", enable_reg_filter=False)
    rendered_tabs.append(("changelog", "변경이력", changelog_html))

    methodology_html = build_methodology_html(project_root, contract)
    rendered_tabs.append(("methodology", "조사 방법·사이트", methodology_html))

    tab_buttons_html = "\n".join(
        f'<button type="button" class="tab-btn{" is-active" if idx == 0 else ""}" '
        f'role="tab" aria-selected="{"true" if idx == 0 else "false"}" '
        f'data-tab="{tid}">{html.escape(label)}</button>'
        for idx, (tid, label, _) in enumerate(rendered_tabs)
    )

    updated_meta = (
        f'<div class="updated-meta" aria-label="최종 갱신 정보">'
        f'<span>최종 갱신 <strong>{html.escape(kst_label)}</strong></span>'
        f'<span class="updated-meta-sep">·</span>'
        f'<span>누적 실행 {runs_count}회</span>'
        f'<span class="updated-meta-sep">·</span>'
        f'<span>UTC {html.escape(last_cutoff)}</span>'
        f"</div>"
    )

    panels_html_parts: list[str] = []
    for idx, (tid, _, content_html) in enumerate(rendered_tabs):
        active_cls = " is-active" if idx == 0 else ""
        prefix = updated_meta if tid == "dashboard" else ""
        panels_html_parts.append(
            f'<article class="doc-panel{active_cls}" data-panel="{tid}" role="tabpanel">'
            f"{prefix}{content_html}"
            f"</article>"
        )

    panels_html = "\n".join(panels_html_parts)

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MX Family Experience Intelligence — 경쟁사 최신 현황</title>
  <style>{CSS_STYLES}</style>
</head>
<body>
  <header class="global-nav">
    <div class="global-nav-brand">
      <span>MX Family Experience Intelligence</span>
      <span class="global-nav-tag">Apple · Google · Xiaomi · Huawei · Samsung</span>
    </div>
    <div class="global-nav-meta">
      <span>갱신 <strong>{html.escape(kst_label)}</strong></span>
      <span>주기 <strong>{html.escape(cadence_label)}</strong></span>
      <span>범위 <strong>7개 권역 (CN 제외)</strong></span>
    </div>
  </header>

  <nav class="sub-nav" aria-label="문서 탭 및 검색">
    <div class="tab-list" role="tablist">
      {tab_buttons_html}
    </div>
    <div class="search-wrap">
      <input id="global-search" class="search-input" type="search" placeholder="키워드·법안·회사 검색…" aria-label="문서 내 표 검색" />
      <span id="search-status" class="search-status"></span>
    </div>
  </nav>

  <main class="page-shell">
    {panels_html}
    <footer class="page-footer">
      MX Family Experience Intelligence (`mx-family-experience`) · 공개 1차 출처 기반 자동 생성 대시보드 · 원문 미확인 항목 미수록 · CN 제외
    </footer>
  </main>

  <script>{JS_SCRIPT}</script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Build offline GHE Pages HTML dashboard from live/*.md")
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--check", action="store_true", help="Verify docs/index.html is up to date without writing")
    args = parser.parse_args()

    project_root: Path = args.project_root.resolve()
    output_path: Path = (args.output or (project_root / "docs" / "index.html")).resolve()

    rendered = build_html(project_root)

    if args.check:
        if not output_path.exists():
            print(f"RESULT: FAIL — {output_path} does not exist. Run scripts/build_dashboard.py.", file=sys.stderr)
            return 1
        existing = output_path.read_text(encoding="utf-8")
        if existing != rendered:
            print(f"RESULT: FAIL — {output_path} is out of date. Run scripts/build_dashboard.py.", file=sys.stderr)
            return 1
        print(f"RESULT: OK — {output_path} is up to date ({len(rendered):,} chars).")
        return 0

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8", newline="\n")
    print(f"RESULT: OK — Built {output_path} ({len(rendered):,} chars).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
