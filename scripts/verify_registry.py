#!/usr/bin/env python3
"""Verify sources/registry.yaml schema, integrity, exclusions, and contract alignment.

Uses PyYAML if installed, otherwise falls back to a built-in minimal YAML parser.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

REQUIRED_FIELDS = [
    "id",
    "competitor",
    "source_type",
    "jurisdiction",
    "jurisdiction_priority",
    "url",
    "title",
    "cadence",
    "primary",
    "owner_role",
    "verified_at",
    "verification_method",
    "notes",
]

VALID_CADENCES = {"daily", "weekly", "biweekly", "monthly"}
VALID_PRIORITIES = {"primary", "secondary", "global"}
VALID_OWNER_ROLES = {"product", "legal", "strategy", "marketing"}
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _strip_comment(line: str) -> str:
    in_single = False
    in_double = False
    escaped = False
    for idx, ch in enumerate(line):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_double:
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or line[idx - 1].isspace():
                return line[:idx].rstrip()
    return line.rstrip()


def _parse_scalar(raw: str) -> Any:
    val = raw.strip()
    if val == "" or val in ("null", "~", "None"):
        return None
    if val == "true":
        return True
    if val == "false":
        return False
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(part) for part in inner.split(",")]
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        if val.startswith('"'):
            return json.loads(val)
        return val[1:-1].replace("''", "'")
    if re.fullmatch(r"-?\d+", val):
        return int(val)
    return val


def load_yaml_file(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    try:
        import yaml  # type: ignore

        loaded = yaml.safe_load(text)
        if not isinstance(loaded, dict):
            raise ValueError("Top-level YAML must be a mapping.")
        return loaded
    except ImportError:
        pass

    # Built-in minimal parser for registry.yaml structure
    root: dict[str, Any] = {}
    current_section: str | None = None
    current_item: dict[str, Any] | None = None

    for raw_line in text.splitlines():
        line = _strip_comment(raw_line)
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip(" "))
        stripped = line.strip()

        if indent == 0:
            current_item = None
            key, _, rest = stripped.partition(":")
            key = key.strip()
            rest = rest.strip()
            if rest == "":
                current_section = key
                root[key] = [] if key == "sources" else {}
            else:
                current_section = None
                root[key] = _parse_scalar(rest)
            continue

        if current_section == "sources":
            if stripped.startswith("- "):
                current_item = {}
                root["sources"].append(current_item)
                kv = stripped[2:].strip()
                if kv:
                    k, _, v = kv.partition(":")
                    current_item[k.strip()] = _parse_scalar(v)
            elif current_item is not None and ":" in stripped:
                k, _, v = stripped.partition(":")
                current_item[k.strip()] = _parse_scalar(v)
        elif current_section is not None and isinstance(root.get(current_section), dict):
            k, _, v = stripped.partition(":")
            root[current_section][k.strip()] = _parse_scalar(v)

    return root


def verify_registry(
    registry_path: Path,
    expect_total: int | None = None,
    exclude_jurisdictions: set[str] | None = None,
    required_jurisdictions: list[str] | None = None,
    contract_path: Path | None = None,
) -> tuple[list[str], dict[str, Any]]:
    errors: list[str] = []
    data = load_yaml_file(registry_path)

    sources = data.get("sources")
    if not isinstance(sources, list):
        errors.append("Top-level 'sources' must be a list.")
        return errors, {}

    yaml_excluded = set()
    j_cfg = data.get("jurisdictions")
    if isinstance(j_cfg, dict) and isinstance(j_cfg.get("excluded"), list):
        yaml_excluded = {str(x).upper() for x in j_cfg["excluded"]}
    excluded_set = yaml_excluded | {x.upper() for x in (exclude_jurisdictions or set())}

    seen_ids: set[str] = set()
    seen_urls: set[str] = set()
    by_jurisdiction: Counter[str] = Counter()
    by_priority: Counter[str] = Counter()
    by_competitor: Counter[str] = Counter()
    by_source_type: Counter[str] = Counter()

    for idx, src in enumerate(sources, start=1):
        if not isinstance(src, dict):
            errors.append(f"Entry #{idx} is not a mapping.")
            continue

        item_label = f"Entry #{idx} (id={src.get('id', '<missing>')})"

        for field in REQUIRED_FIELDS:
            if field not in src or src[field] is None:
                errors.append(f"{item_label}: missing required field '{field}'.")
            elif isinstance(src[field], str) and src[field].strip() == "":
                errors.append(f"{item_label}: empty required field '{field}'.")

        src_id = src.get("id")
        if isinstance(src_id, str) and src_id.strip():
            if not ID_RE.match(src_id):
                errors.append(f"{item_label}: id '{src_id}' must be lowercase-hyphen.")
            if src_id in seen_ids:
                errors.append(f"{item_label}: duplicate id '{src_id}'.")
            seen_ids.add(src_id)

        url = src.get("url")
        if isinstance(url, str) and url.strip():
            if not url.startswith(("http://", "https://")):
                errors.append(f"{item_label}: invalid url '{url}'.")
            norm_url = url.strip().rstrip("/")
            if norm_url in seen_urls:
                errors.append(f"{item_label}: duplicate url '{url}'.")
            seen_urls.add(norm_url)

        cadence = src.get("cadence")
        if cadence is not None and cadence not in VALID_CADENCES:
            errors.append(f"{item_label}: invalid cadence '{cadence}'.")

        priority = src.get("jurisdiction_priority")
        if priority is not None and priority not in VALID_PRIORITIES:
            errors.append(f"{item_label}: invalid jurisdiction_priority '{priority}'.")

        owner_role = src.get("owner_role")
        if owner_role is not None and owner_role not in VALID_OWNER_ROLES:
            errors.append(f"{item_label}: invalid owner_role '{owner_role}'.")

        if "primary" in src and not isinstance(src["primary"], bool):
            errors.append(f"{item_label}: 'primary' must be boolean.")

        jur = str(src.get("jurisdiction", "")).upper()
        if jur in excluded_set:
            errors.append(f"{item_label}: excluded jurisdiction '{jur}' found in registry.")

        if jur:
            by_jurisdiction[jur] += 1
        if priority:
            by_priority[str(priority)] += 1
        if src.get("competitor"):
            by_competitor[str(src["competitor"])] += 1
        if src.get("source_type"):
            by_source_type[str(src["source_type"])] += 1

    total = len(sources)
    if expect_total is not None and total != expect_total:
        errors.append(f"Expected total {expect_total}, got {total}.")

    if required_jurisdictions:
        for req_j in required_jurisdictions:
            rj = req_j.strip().upper()
            if rj and by_jurisdiction.get(rj, 0) == 0:
                errors.append(f"Required jurisdiction '{rj}' has 0 sources.")

    if contract_path is not None:
        contract = json.loads(contract_path.read_text(encoding="utf-8"))
        sr = contract.get("source_registry", {})
        if sr.get("total_sources") != total:
            errors.append(
                f"Contract mismatch: source_registry.total_sources={sr.get('total_sources')} != registry {total}."
            )
        if dict(sr.get("by_jurisdiction", {})) != dict(by_jurisdiction):
            errors.append(
                f"Contract mismatch: by_jurisdiction={sr.get('by_jurisdiction')} != registry {dict(by_jurisdiction)}."
            )
        if dict(sr.get("by_source_type", {})) != dict(by_source_type):
            errors.append(
                f"Contract mismatch: by_source_type={sr.get('by_source_type')} != registry {dict(by_source_type)}."
            )

    summary = {
        "total": total,
        "by_jurisdiction": dict(sorted(by_jurisdiction.items())),
        "by_priority": dict(sorted(by_priority.items())),
        "by_competitor": dict(sorted(by_competitor.items())),
        "by_source_type": dict(sorted(by_source_type.items())),
    }
    return errors, summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify sources/registry.yaml.")
    parser.add_argument("registry", help="Path to registry.yaml")
    parser.add_argument("--expect-total", type=int, default=None, help="Expected total source count.")
    parser.add_argument("--exclude", default="", help="Comma-separated excluded jurisdictions (e.g. CN).")
    parser.add_argument(
        "--jurisdictions",
        default="",
        help="Comma-separated jurisdictions that must each have >= 1 source.",
    )
    parser.add_argument("--contract", default="", help="Optional watch contract JSON to cross-check.")
    args = parser.parse_args(argv)

    registry_path = Path(args.registry)
    if not registry_path.is_file():
        print(f"[ERR] Registry file not found: {registry_path}")
        print("RESULT: FAIL")
        return 1

    exclude_set = {x.strip().upper() for x in args.exclude.split(",") if x.strip()}
    req_jurs = [x.strip().upper() for x in args.jurisdictions.split(",") if x.strip()]
    contract_path = Path(args.contract) if args.contract else None

    errors, summary = verify_registry(
        registry_path=registry_path,
        expect_total=args.expect_total,
        exclude_jurisdictions=exclude_set,
        required_jurisdictions=req_jurs,
        contract_path=contract_path,
    )

    print(f"Total sources: {summary.get('total', 0)}")
    print(f"By jurisdiction: {summary.get('by_jurisdiction', {})}")
    print(f"By priority:     {summary.get('by_priority', {})}")
    print(f"By competitor:   {summary.get('by_competitor', {})}")
    print(f"By source_type:  {summary.get('by_source_type', {})}")

    for err in errors:
        print(f"  [ERR] {err}")

    if errors:
        print("RESULT: FAIL")
        return 1
    print("RESULT: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
