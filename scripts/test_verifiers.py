#!/usr/bin/env python3
"""Self-test suite (positive + negative cases) for the 3 verification scripts (Guide Section 7.2)."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent


def run_script(script: str, args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPTS_DIR / script), *args],
        capture_output=True,
        text=True,
    )


def assert_code(name: str, res: subprocess.CompletedProcess[str], expected: int) -> None:
    if res.returncode != expected:
        raise AssertionError(
            f"[{name}] expected exit {expected}, got {res.returncode}\nSTDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}"
        )
    print(f"  [PASS] {name} (exit={res.returncode})")


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        # --- 1. verify_citations.py ---
        good_doc = root / "good.md"
        good_doc.write_text(
            "# 테스트\n\n애플의 가족 공유 기능은 공식 문서에 명시되어 있다 [1].\n\n"
            "## 정보 미확인 항목\n\n- 세부 지표: 정보 미확인 (사유: 1차 출처 미확보)\n\n"
            "## 2. 출처 목록\n\n### Sources\n"
            "[1] https://www.apple.com/family-sharing/ — Family Sharing | 발행일: 게시일 미표기 | 원문 열람\n",
            encoding="utf-8",
        )
        assert_code("citations: valid doc", run_script("verify_citations.py", ["--han", str(good_doc)]), 0)

        dangling_doc = root / "dangling.md"
        dangling_doc.write_text(
            "# 테스트\n\n주장 [1] 및 누락 [2].\n\n### Sources\n"
            "[1] https://example.com/a — A | 발행일: 2026-12-25 | 원문 열람\n",
            encoding="utf-8",
        )
        assert_code("citations: dangling [2] fails", run_script("verify_citations.py", [str(dangling_doc)]), 1)

        dup_doc = root / "dup.md"
        dup_doc.write_text(
            "# 테스트\n\n주장 [1] [2].\n\n### Sources\n"
            "[1] https://example.com/a — A | 발행일: 2026-12-25 | 원문 열람\n"
            "[2] https://example.com/a — A dup | 발행일: 2026-12-25 | 원문 열람\n",
            encoding="utf-8",
        )
        assert_code("citations: duplicate URL fails", run_script("verify_citations.py", [str(dup_doc)]), 1)

        excl_doc = root / "excl.md"
        excl_doc.write_text(
            "# 테스트\n\n중국 페이지 인용 [1].\n\n### Sources\n"
            "[1] https://consumer.huawei.com/cn/support/ — Huawei CN (excluded) | 발행일: 2026-12-25 | 원문 열람\n",
            encoding="utf-8",
        )
        assert_code(
            "citations: excluded regex fails",
            run_script("verify_citations.py", ["--excluded-regex", "excluded|/cn/", str(excl_doc)]),
            1,
        )

        han_doc = root / "han.md"
        han_doc.write_text(
            "# 테스트\n\n未成年者 보호 정책 [1].\n\n### Sources\n"
            "[1] https://example.com/a — A | 발행일: 2026-12-25 | 원문 열람\n",
            encoding="utf-8",
        )
        assert_code("citations: --han catches Hanja", run_script("verify_citations.py", ["--han", str(han_doc)]), 1)

        # --- 2. verify_registry.py ---
        good_reg = root / "good_registry.yaml"
        good_reg.write_text(
            'schema_version: 1\njurisdictions:\n  primary: [US]\n  excluded: [CN]\nsources:\n'
            '  - id: apple-newsroom-us\n    competitor: apple\n    source_type: newsroom\n'
            '    jurisdiction: US\n    jurisdiction_priority: primary\n'
            '    url: "https://www.apple.com/newsroom/"\n    title: "Newsroom - Apple"\n'
            '    cadence: weekly\n    primary: true\n    owner_role: strategy\n'
            '    verified_at: "2026-12-25T00:00:00Z"\n    verification_method: curl\n'
            '    notes: "Apple US newsroom"\n',
            encoding="utf-8",
        )
        assert_code(
            "registry: valid yaml",
            run_script("verify_registry.py", [str(good_reg), "--expect-total", "1", "--exclude", "CN"]),
            0,
        )

        bad_reg_cn = root / "bad_reg_cn.yaml"
        bad_reg_cn.write_text(
            good_reg.read_text(encoding="utf-8").replace("jurisdiction: US", "jurisdiction: CN"),
            encoding="utf-8",
        )
        assert_code(
            "registry: excluded CN fails",
            run_script("verify_registry.py", [str(bad_reg_cn), "--exclude", "CN"]),
            1,
        )

        bad_reg_missing = root / "bad_reg_missing.yaml"
        bad_reg_missing.write_text(
            good_reg.read_text(encoding="utf-8").replace('    title: "Newsroom - Apple"\n', '    title: ""\n'),
            encoding="utf-8",
        )
        assert_code(
            "registry: empty title fails",
            run_script("verify_registry.py", [str(bad_reg_missing)]),
            1,
        )

        # --- 3. verify_watch_contract.py ---
        good_contract = {
            "schema": "competitor-news-monitor/watch-contract",
            "schema_version": 1,
            "watch_slug": "test-watch",
            "watch_name": "Test Watch",
            "created_at": "2026-12-25T00:00:00Z",
            "purpose": "test",
            "audience": {"primary": "planner", "reading_context": "decision", "language": "ko"},
            "watchlist": [{"company": "Apple", "canonical_name": "Apple Inc.", "domains": ["apple.com"], "products": ["iOS"]}],
            "jurisdictions": {"primary": ["US"], "secondary": [], "excluded": ["CN"]},
            "event_categories": [{"id": "policy", "label": "정책", "description": "정책 변화", "requires_primary_source": True}],
            "materiality_threshold": {
                "scoring_dimensions": [{"id": "directness", "label": "직접성", "description": "관련성"}],
                "include_rule": "directness >= 2",
                "exclude_rules": ["no snippet"],
                "silence_rule": "no send if 0",
            },
            "cadence": {"digest": "weekly", "digest_day": "monday", "digest_time_local": "09:00", "timezone": "Asia/Seoul", "search_overlap_hours": 48},
            "source_registry": {"path": str(good_reg), "total_sources": 1, "by_jurisdiction": {"US": 1}, "by_source_type": {"newsroom": 1}},
            "last_cutoff": None,
            "cutoff_advance_rule": "success only",
            "coverage_state": {"as_of": None, "sources_total": 0, "sources_covered": 0, "coverage_gaps": []},
            "deduplication": {"key": "underlying_event", "rule": "once"},
            "digest_template": "templates/digest-template.md",
            "output_language": "ko",
            "citation_rule": "primary url + timestamp",
            "constraints": ["public only"],
            "run_history": [],
        }
        good_contract_path = root / "good_contract.json"
        good_contract_path.write_text(json.dumps(good_contract, ensure_ascii=False, indent=2), encoding="utf-8")
        assert_code(
            "contract: valid + registry match",
            run_script("verify_watch_contract.py", [str(good_contract_path), "--registry", str(good_reg)]),
            0,
        )

        bad_contract = json.loads(good_contract_path.read_text(encoding="utf-8"))
        bad_contract["source_registry"]["total_sources"] = 99
        bad_contract_path = root / "bad_contract.json"
        bad_contract_path.write_text(json.dumps(bad_contract, ensure_ascii=False, indent=2), encoding="utf-8")
        assert_code(
            "contract: count mismatch fails",
            run_script("verify_watch_contract.py", [str(bad_contract_path), "--registry", str(good_reg)]),
            1,
        )

    print("\nALL SELF-TESTS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
