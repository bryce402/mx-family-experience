#!/usr/bin/env python3
"""Verify watch contract JSON structure, counts, and optional registry cross-check."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from verify_registry import load_yaml_file

REQUIRED_KEYS = [
    "watchlist",
    "jurisdictions",
    "event_categories",
    "materiality_threshold",
    "cadence",
    "source_registry",
    "last_cutoff",
    "cutoff_advance_rule",
    "coverage_state",
    "deduplication",
    "digest_template",
    "output_language",
    "citation_rule",
    "constraints",
    "run_history",
]

RECOMMENDED_KEYS = [
    "schema",
    "schema_version",
    "watch_slug",
    "watch_name",
    "created_at",
    "purpose",
    "audience",
]


def verify_contract(
    contract_path: Path,
    registry_path: Path | None = None,
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    data = json.loads(contract_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        return ["Top-level contract JSON must be an object."], warnings

    for key in REQUIRED_KEYS:
        if key not in data:
            errors.append(f"Missing required key: '{key}'.")

    for key in RECOMMENDED_KEYS:
        if key not in data:
            warnings.append(f"Missing recommended key: '{key}'.")

    # Watchlist
    wl = data.get("watchlist")
    if not isinstance(wl, list) or len(wl) == 0:
        errors.append("'watchlist' must be a non-empty list.")
    else:
        for i, item in enumerate(wl, start=1):
            if not isinstance(item, dict):
                errors.append(f"watchlist[{i}] must be an object.")
                continue
            for k in ("company", "canonical_name", "domains", "products"):
                if not item.get(k):
                    errors.append(f"watchlist[{i}] missing or empty '{k}'.")

    # Jurisdictions
    jurs = data.get("jurisdictions")
    if not isinstance(jurs, dict):
        errors.append("'jurisdictions' must be an object.")
    else:
        for k in ("primary", "secondary", "excluded"):
            if k not in jurs or not isinstance(jurs[k], list):
                errors.append(f"jurisdictions.{k} must be a list.")

    # Event categories
    cats = data.get("event_categories")
    if not isinstance(cats, list) or len(cats) == 0:
        errors.append("'event_categories' must be a non-empty list.")
    else:
        for i, cat in enumerate(cats, start=1):
            if not isinstance(cat, dict):
                errors.append(f"event_categories[{i}] must be an object.")
                continue
            for k in ("id", "label", "description", "requires_primary_source"):
                if k not in cat:
                    errors.append(f"event_categories[{i}] missing '{k}'.")

    # Materiality threshold
    mt = data.get("materiality_threshold")
    if not isinstance(mt, dict):
        errors.append("'materiality_threshold' must be an object.")
    else:
        dims = mt.get("scoring_dimensions")
        if not isinstance(dims, list) or len(dims) == 0:
            errors.append("materiality_threshold.scoring_dimensions must be a non-empty list.")
        for k in ("include_rule", "exclude_rules", "silence_rule"):
            if not mt.get(k):
                errors.append(f"materiality_threshold missing or empty '{k}'.")

    # Cadence
    cad = data.get("cadence")
    if not isinstance(cad, dict):
        errors.append("'cadence' must be an object.")
    else:
        for k in ("digest", "digest_day", "digest_time_local", "timezone", "search_overlap_hours"):
            if k not in cad or cad[k] in (None, ""):
                errors.append(f"cadence missing or empty '{k}'.")

    # Source registry counts
    sr = data.get("source_registry")
    if not isinstance(sr, dict):
        errors.append("'source_registry' must be an object.")
    else:
        total = sr.get("total_sources")
        by_jur = sr.get("by_jurisdiction")
        by_type = sr.get("by_source_type")
        if not isinstance(total, int) or total < 0:
            errors.append("source_registry.total_sources must be a non-negative integer.")
        if not isinstance(by_jur, dict):
            errors.append("source_registry.by_jurisdiction must be an object.")
        elif isinstance(total, int) and sum(by_jur.values()) != total:
            errors.append(
                f"Sum of by_jurisdiction ({sum(by_jur.values())}) != total_sources ({total})."
            )
        if not isinstance(by_type, dict):
            errors.append("source_registry.by_source_type must be an object.")
        elif isinstance(total, int) and sum(by_type.values()) != total:
            errors.append(
                f"Sum of by_source_type ({sum(by_type.values())}) != total_sources ({total})."
            )

        # Coverage state snapshot check (warning only when as_of is set)
        cs = data.get("coverage_state")
        if isinstance(cs, dict) and cs.get("as_of") is not None:
            cs_total = cs.get("sources_total")
            if isinstance(total, int) and cs_total != total:
                warnings.append(
                    f"coverage_state.sources_total ({cs_total}) != source_registry.total_sources ({total}) — snapshot difference."
                )

        # Optional cross-check with actual registry.yaml
        if registry_path is not None:
            if not registry_path.is_file():
                errors.append(f"Registry file not found for cross-check: {registry_path}")
            else:
                reg_data = load_yaml_file(registry_path)
                sources = reg_data.get("sources", [])
                actual_total = len(sources)
                actual_by_jur = dict(Counter(str(s.get("jurisdiction", "")).upper() for s in sources))
                actual_by_type = dict(Counter(str(s.get("source_type", "")) for s in sources))
                if total != actual_total:
                    errors.append(
                        f"Registry cross-check failed: contract total_sources={total} != actual {actual_total}."
                    )
                if isinstance(by_jur, dict) and by_jur != actual_by_jur:
                    errors.append(
                        f"Registry cross-check failed: by_jurisdiction={by_jur} != actual {actual_by_jur}."
                    )
                if isinstance(by_type, dict) and by_type != actual_by_type:
                    errors.append(
                        f"Registry cross-check failed: by_source_type={by_type} != actual {actual_by_type}."
                    )

    if not isinstance(data.get("run_history"), list):
        errors.append("'run_history' must be a list.")

    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify watch contract JSON.")
    parser.add_argument("contract", help="Path to watch contract JSON.")
    parser.add_argument("--registry", default="", help="Optional path to registry.yaml for cross-check.")
    args = parser.parse_args(argv)

    contract_path = Path(args.contract)
    if not contract_path.is_file():
        print(f"[ERR] Contract file not found: {contract_path}")
        print("RESULT: FAIL")
        return 1

    registry_path = Path(args.registry) if args.registry else None
    errors, warnings = verify_contract(contract_path, registry_path)

    for w in warnings:
        print(f"  [WARN] {w}")
    for e in errors:
        print(f"  [ERR]  {e}")

    if errors:
        print("RESULT: FAIL")
        return 1
    print("RESULT: OK — 문제 없음")
    return 0


if __name__ == "__main__":
    sys.exit(main())
