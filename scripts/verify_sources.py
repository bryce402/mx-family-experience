#!/usr/bin/env python3
"""Verify candidate source URLs via curl and generate registry.yaml + verified.json + verification-log.json.

Strict success criteria (Guide Phase 1):
- HTTP 200
- Body length > 500 bytes
- Non-empty HTML <title> that is not a bot-challenge / block page
- Excluded jurisdictions (e.g. CN) are never placed into registry.yaml; recorded in verified.json['excluded'].
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import html
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from typing import Any

from update_contract import atomic_write_text

CHROME_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)

TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.IGNORECASE | re.DOTALL)
OG_TITLE_RE = re.compile(
    r'<meta[^>]+property=["\']og:title["\'][^>]+content=["\']([^"\']+)["\']',
    re.IGNORECASE,
)
BLOCKED_TITLE_PATTERNS = [
    "just a moment",
    "attention required",
    "access denied",
    "403 forbidden",
    "404 not found",
    "page not found",
    "robot check",
    "pardon our interruption",
    "are you a robot",
    "verify you are human",
    "cloudflare",
    "request blocked",
    "error 403",
    "error 404",
]


def extract_title(raw_bytes: bytes) -> str:
    text = raw_bytes.decode("utf-8", errors="ignore")
    m = TITLE_RE.search(text)
    title = ""
    if m:
        title = re.sub(r"\s+", " ", html.unescape(m.group(1))).strip()
    if not title:
        m_og = OG_TITLE_RE.search(text)
        if m_og:
            title = re.sub(r"\s+", " ", html.unescape(m_og.group(1))).strip()
    return title


EXACT_SHELL_TITLES = {
    "document",
    "loading",
    "redirecting",
    "search | huawei support global",
}


def is_blocked_title(title: str) -> bool:
    low = title.strip().lower()
    if low in EXACT_SHELL_TITLES:
        return True
    return any(pat in low for pat in BLOCKED_TITLE_PATTERNS)


def probe_url(candidate: dict[str, Any], timeout_sec: int = 30) -> dict[str, Any]:
    url = candidate["url"]
    checked_at = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    curl_bin = "curl.exe" if os.name == "nt" else "curl"

    fd, body_tmp = tempfile.mkstemp(prefix="verify_body_")
    os.close(fd)
    try:
        cmd = [
            curl_bin,
            "-sS",
            "-L",
            "--max-time",
            str(timeout_sec),
            "--compressed",
            "-A",
            CHROME_UA,
            "-H",
            "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "-H",
            "Accept-Language: ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
            "-o",
            body_tmp,
            "-w",
            "%{http_code}\t%{url_effective}\t%{size_download}",
            url,
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        body_bytes = Path(body_tmp).read_bytes() if Path(body_tmp).exists() else b""
    finally:
        if os.path.exists(body_tmp):
            os.unlink(body_tmp)

    if proc.returncode != 0:
        return {
            "id": candidate["id"],
            "url": url,
            "final_url": None,
            "http_status": None,
            "body_bytes": len(body_bytes),
            "title": "",
            "ok": False,
            "verification_method": "curl",
            "verified_at": checked_at,
            "failure_reason": f"curl_exit_{proc.returncode}: {proc.stderr.strip()[:200]}",
            "candidate": candidate,
        }

    parts = proc.stdout.strip().split("\t")
    try:
        http_status = int(parts[0])
    except (IndexError, ValueError):
        http_status = 0
    final_url = parts[1] if len(parts) > 1 else url
    size_bytes = len(body_bytes)
    title = extract_title(body_bytes)

    ok = True
    failure_reason = ""
    if http_status != 200:
        ok = False
        failure_reason = f"HTTP {http_status}"
    elif size_bytes <= 500:
        ok = False
        failure_reason = f"body_too_small ({size_bytes} bytes <= 500)"
    elif not title:
        ok = False
        failure_reason = "empty_title (possible JS shell)"
    elif is_blocked_title(title):
        ok = False
        failure_reason = f"blocked_or_error_page_title ({title[:80]})"

    return {
        "id": candidate["id"],
        "url": url,
        "final_url": final_url,
        "http_status": http_status,
        "body_bytes": size_bytes,
        "title": title,
        "ok": ok,
        "verification_method": "curl",
        "verified_at": checked_at,
        "failure_reason": failure_reason,
        "candidate": candidate,
    }


def yaml_quote(val: str) -> str:
    return json.dumps(val, ensure_ascii=False)


def render_registry_yaml(
    passed: list[dict[str, Any]],
    generated_at: str,
    primary_jurs: list[str],
    secondary_jurs: list[str],
    excluded_jurs: list[str],
) -> str:
    lines: list[str] = [
        "# MX Family Experience Intelligence — Verified Source Registry",
        "# Only sources that passed strict reachability verification (HTTP 200 + >500 bytes + non-empty title) are included.",
        "schema_version: 1",
        f'generated_at: "{generated_at}"',
        'verified_by: "scripts/verify_sources.py (curl)"',
        'verification_log: "sources/verified.json"',
        "",
        "jurisdictions:",
        f"  primary: [{', '.join(primary_jurs)}]",
        f"  secondary: [{', '.join(secondary_jurs)}]",
        "  global: [GLOBAL]",
        f"  excluded: [{', '.join(excluded_jurs)}]",
        "",
        "cadence_policy:",
        '  daily: "뉴스룸·보도자료"',
        '  weekly: "규제기관, 앱스토어 연령·심사 정책, 개발자 문서, 제품·가족·보호자 기능, 가격·요금제, 프로모션, 안전·프라이버시 정책, 저널리즘"',
        "",
        "sources:",
    ]

    for item in passed:
        c = item["candidate"]
        title = item["title"]
        lines.append(f"  - id: {c['id']}")
        lines.append(f"    competitor: {c['competitor']}")
        lines.append(f"    source_type: {c['source_type']}")
        lines.append(f"    jurisdiction: {c['jurisdiction']}")
        lines.append(f"    jurisdiction_priority: {c['jurisdiction_priority']}")
        if c.get("country"):
            lines.append(f"    country: {c['country']}")
        lines.append(f"    url: {yaml_quote(c['url'])}")
        lines.append(f"    title: {yaml_quote(title)}")
        lines.append(f"    cadence: {c['cadence']}")
        lines.append(f"    primary: {'true' if c.get('primary', True) else 'false'}")
        lines.append(f"    owner_role: {c['owner_role']}")
        lines.append(f"    verified_at: {yaml_quote(item['verified_at'])}")
        lines.append(f"    verification_method: {item['verification_method']}")
        lines.append(f"    notes: {yaml_quote(c['notes'])}")
        if item.get("access_note"):
            lines.append(f"    access_note: {yaml_quote(item['access_note'])}")

    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify candidate sources and build registry.yaml.")
    parser.add_argument("candidates_json", help="Path to candidate sources JSON file.")
    parser.add_argument("--out-dir", default="sources", help="Output directory (default: sources).")
    parser.add_argument("--workers", type=int, default=8, help="Concurrent curl workers (default: 8).")
    parser.add_argument("--timeout", type=int, default=30, help="Per-URL timeout seconds (default: 30).")
    args = parser.parse_args(argv)

    cfg = json.loads(Path(args.candidates_json).read_text(encoding="utf-8"))
    candidates = cfg["candidates"]
    excluded_jurs = [j.upper() for j in cfg.get("excluded_jurisdictions", ["CN"])]
    primary_jurs = cfg.get("primary_jurisdictions", ["KR", "US", "EU", "UK", "LATAM"])
    secondary_jurs = cfg.get("secondary_jurisdictions", ["SEA", "MENA"])
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    results: list[dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = [pool.submit(probe_url, c, args.timeout) for c in candidates]
        for fut in concurrent.futures.as_completed(futs):
            results.append(fut.result())

    # Preserve input order
    order_map = {c["id"]: i for i, c in enumerate(candidates)}
    results.sort(key=lambda r: order_map[r["id"]])

    passed: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []
    raw_log: list[dict[str, Any]] = []

    seen_urls: set[str] = set()
    for r in results:
        c = r["candidate"]
        raw_entry = {k: v for k, v in r.items() if k != "candidate"}
        raw_log.append(raw_entry)

        jur = str(c["jurisdiction"]).upper()
        if jur in excluded_jurs:
            excluded.append(
                {
                    "id": c["id"],
                    "competitor": c["competitor"],
                    "jurisdiction": jur,
                    "url": c["url"],
                    "exclusion_reason": c.get("exclusion_reason", "사용자 지시로 제외 관할권(CN) 완전 배제"),
                    "reachability_probe": {
                        "http_status": r["http_status"],
                        "body_bytes": r["body_bytes"],
                        "title": r["title"],
                        "reachable": r["ok"],
                        "checked_at": r["verified_at"],
                    },
                }
            )
            continue

        norm_url = c["url"].strip().rstrip("/")
        if r["ok"] and norm_url not in seen_urls:
            seen_urls.add(norm_url)
            passed.append(r)
        elif r["ok"] and norm_url in seen_urls:
            failures.append(
                {
                    "id": c["id"],
                    "competitor": c["competitor"],
                    "jurisdiction": jur,
                    "source_type": c["source_type"],
                    "url": c["url"],
                    "http_status": r["http_status"],
                    "body_bytes": r["body_bytes"],
                    "title": r["title"],
                    "failure_reason": "duplicate_url",
                    "checked_at": r["verified_at"],
                }
            )
        else:
            failures.append(
                {
                    "id": c["id"],
                    "competitor": c["competitor"],
                    "jurisdiction": jur,
                    "source_type": c["source_type"],
                    "url": c["url"],
                    "http_status": r["http_status"],
                    "body_bytes": r["body_bytes"],
                    "title": r["title"],
                    "failure_reason": r["failure_reason"],
                    "checked_at": r["verified_at"],
                }
            )

    now_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    registry_text = render_registry_yaml(passed, now_utc, primary_jurs, secondary_jurs, excluded_jurs)

    verified_summary = {
        "schema_version": 1,
        "generated_at": now_utc,
        "counts": {
            "candidates_total": len(candidates),
            "passed": len(passed),
            "failures": len(failures),
            "excluded": len(excluded),
            "invariant_check_ok": (len(passed) + len(failures) + len(excluded) == len(candidates)),
        },
        "by_jurisdiction_passed": dict(sorted(Counter(r["candidate"]["jurisdiction"] for r in passed).items())),
        "by_competitor_passed": dict(sorted(Counter(r["candidate"]["competitor"] for r in passed).items())),
        "by_source_type_passed": dict(sorted(Counter(r["candidate"]["source_type"] for r in passed).items())),
        "failures": failures,
        "excluded": excluded,
    }

    atomic_write_text(out_dir / "registry.yaml", registry_text, backup=False)
    atomic_write_text(
        out_dir / "verified.json",
        json.dumps(verified_summary, ensure_ascii=False, indent=2) + "\n",
        backup=False,
    )
    atomic_write_text(
        out_dir / "verification-log.json",
        json.dumps(raw_log, ensure_ascii=False, indent=2) + "\n",
        backup=False,
    )

    print(
        f"Done: candidates={len(candidates)}, passed={len(passed)}, "
        f"failures={len(failures)}, excluded={len(excluded)}"
    )
    if failures:
        print("\nFailed URLs:")
        for f in failures:
            print(f"  - [{f['id']}] {f['url']} -> {f['failure_reason']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
