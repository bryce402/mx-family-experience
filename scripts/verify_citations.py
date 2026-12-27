#!/usr/bin/env python3
"""Verify citation integrity in competitive intelligence markdown documents.

Checks:
- 1:1 match between body citations [n] and ### Sources entries
- Duplicate source numbers or duplicate URLs
- Missing/invalid URLs
- Excluded-source citations (via regex and/or verified.json excluded URLs)
- Optional Hanja/Kana mixing check (--han)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SOURCE_HEADER_RE = re.compile(r"^###\s+Sources\s*$", re.MULTILINE)
SOURCES_SECTION_RE = re.compile(r"^##\s+(?:\d+\.\s*)?출처\s*목록\s*$", re.MULTILINE)
SOURCE_LINE_RE = re.compile(r"^\[(\d+)\]\s*(.*)$")
URL_RE = re.compile(r"^https?://\S+")
BODY_CITATION_RE = re.compile(r"(?<!\[)\[(\d+)\](?!\s*[\(:])")
HAN_KANA_RE = re.compile(r"[\u4e00-\u9fff\u3040-\u30ff]")
FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`]*`")


def strip_code(text: str) -> str:
    text = FENCED_CODE_RE.sub("", text)
    return INLINE_CODE_RE.sub("", text)


def load_excluded_urls(verified_json_path: Path | None) -> set[str]:
    if not verified_json_path:
        return set()
    data = json.loads(verified_json_path.read_text(encoding="utf-8"))
    urls: set[str] = set()
    for item in data.get("excluded", []):
        if isinstance(item, dict) and item.get("url"):
            urls.add(item["url"].strip().rstrip("/"))
    return urls


def verify_document(
    path: Path,
    check_han: bool = False,
    excluded_regex: re.Pattern[str] | None = None,
    excluded_urls: set[str] | None = None,
) -> tuple[list[str], list[str], int]:
    errors: list[str] = []
    warnings: list[str] = []

    text = path.read_text(encoding="utf-8")
    m_sources = SOURCE_HEADER_RE.search(text)
    if not m_sources:
        errors.append("Missing '### Sources' section.")
        return errors, warnings, 0

    m_sec = SOURCES_SECTION_RE.search(text)
    body_end = m_sec.start() if (m_sec and m_sec.start() < m_sources.start()) else m_sources.start()
    body = text[:body_end]
    sources_block = text[m_sources.end() :]

    # Stop at next heading if any exists after ### Sources
    next_heading = re.search(r"^#{1,3}\s+", sources_block, re.MULTILINE)
    if next_heading:
        sources_block = sources_block[: next_heading.start()]

    defined: dict[int, tuple[str, str]] = {}
    seen_urls: dict[str, int] = {}

    for raw_line in sources_block.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        m = SOURCE_LINE_RE.match(line)
        if not m:
            continue
        num = int(m.group(1))
        rest = m.group(2).strip()

        if num in defined:
            errors.append(f"Duplicate source number [{num}] in Sources.")

        m_url = URL_RE.match(rest)
        if not m_url:
            errors.append(f"Source [{num}] has missing or invalid URL: {rest!r}")
            url = ""
        else:
            url = m_url.group(0).rstrip(".,;)")
            norm_url = url.rstrip("/")
            if norm_url in seen_urls:
                errors.append(
                    f"Duplicate URL in Sources: [{seen_urls[norm_url]}] and [{num}] -> {url}"
                )
            else:
                seen_urls[norm_url] = num

        defined[num] = (url, line)

    body_clean = strip_code(body)
    cited = {int(m.group(1)) for m in BODY_CITATION_RE.finditer(body_clean)}

    dangling = sorted(cited - set(defined.keys()))
    unused = sorted(set(defined.keys()) - cited)

    if dangling:
        errors.append(f"Dangling citations in body (not in Sources): {dangling}")
    if unused:
        errors.append(f"Unused sources in Sources (not cited in body): {unused}")

    excluded_urls = excluded_urls or set()
    for num in sorted(cited):
        if num not in defined:
            continue
        url, line = defined[num]
        if excluded_regex and excluded_regex.search(line):
            errors.append(f"Excluded source cited in body: [{num}] matches excluded regex -> {line}")
        if url and url.rstrip("/") in excluded_urls:
            errors.append(f"Excluded URL cited in body (from verified.json): [{num}] -> {url}")

    if check_han:
        in_code = False
        for lineno, raw_line in enumerate(body.splitlines(), start=1):
            if raw_line.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            cleaned_line = INLINE_CODE_RE.sub("", re.sub(r"https?://\S+", "", raw_line))
            if HAN_KANA_RE.search(cleaned_line):
                errors.append(f"Line {lineno}: Hanja/Kana character detected -> {raw_line.strip()}")

    return errors, warnings, len(defined)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify citations in markdown reports.")
    parser.add_argument("files", nargs="+", help="Markdown file(s) to verify.")
    parser.add_argument("--han", action="store_true", help="Check for mixed Hanja/Kana characters.")
    parser.add_argument(
        "--excluded-regex",
        default="",
        help="Regex matching excluded sources that must not be cited in body.",
    )
    parser.add_argument(
        "--verified-json",
        default="",
        help="Optional path to sources/verified.json to cross-check excluded URLs.",
    )
    args = parser.parse_args(argv)

    excluded_re = re.compile(args.excluded_regex, re.IGNORECASE) if args.excluded_regex else None
    excluded_urls = load_excluded_urls(Path(args.verified_json)) if args.verified_json else set()

    overall_ok = True
    for file_str in args.files:
        path = Path(file_str)
        if not path.is_file():
            print(f"[FAIL] {path}: File not found.")
            overall_ok = False
            continue
        errors, warnings, count = verify_document(
            path,
            check_han=args.han,
            excluded_regex=excluded_re,
            excluded_urls=excluded_urls,
        )
        print(f"=== {path} (sources: {count}) ===")
        for w in warnings:
            print(f"  [WARN] {w}")
        for e in errors:
            print(f"  [ERR]  {e}")
        if errors:
            print("RESULT: FAIL")
            overall_ok = False
        else:
            print("RESULT: OK")

    return 0 if overall_ok else 1


if __name__ == "__main__":
    sys.exit(main())
