#!/usr/bin/env python3
"""Manage monitored intelligence sites easily via CLI or Excel-friendly CSV (sources/sites.csv).

Commands:
  export   Generate sources/sites.csv from existing candidates.json / registry.yaml / verified.json
  list     Display monitored sites (filterable by --target, --region, --cadence)
  add      Add a single site, probe reachability, sync registry/contract/dashboard, and verify
  remove   Remove (or --disable) a site by ID or URL, sync registry/contract/dashboard, and verify
  sync     Apply edits made in sources/sites.csv (Excel) to registry/contract/dashboard and verify

Zero external dependencies (Python 3 standard library only).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import datetime as dt
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from update_contract import atomic_write_text  # noqa: E402
from verify_sources import probe_url, render_registry_yaml  # noqa: E402

CSV_COLUMNS = [
    "active",
    "id",
    "target",
    "region",
    "source_type",
    "cadence",
    "url",
    "title",
    "notes",
    "country",
    "primary",
    "owner_role",
    "last_status",
]

VALID_TARGETS = {"apple", "google", "xiaomi", "huawei", "samsung", "regulator", "journalism"}
PRIMARY_REGIONS = ["KR", "US", "EU", "UK", "LATAM"]
SECONDARY_REGIONS = ["SEA", "MENA"]
EXCLUDED_REGIONS = ["CN"]
VALID_REGIONS = set(PRIMARY_REGIONS + SECONDARY_REGIONS + ["GLOBAL"])

VALID_SOURCE_TYPES = {
    "newsroom",
    "regulator",
    "appstore_age_policy",
    "developer_docs",
    "policy_safety",
    "product_family",
    "family_service",
    "family_plan",
    "promotion",
    "journalism",
    "ad_library",
}

DEFAULT_OWNER_BY_TYPE = {
    "newsroom": "strategy",
    "regulator": "legal",
    "appstore_age_policy": "product",
    "developer_docs": "product",
    "policy_safety": "legal",
    "product_family": "product",
    "family_service": "product",
    "family_plan": "marketing",
    "promotion": "marketing",
    "journalism": "strategy",
    "ad_library": "marketing",
}

INITIAL_DISABLED_IDS = {
    "samsung-kids-kr",
    "samsung-kids-us",
    "samsung-kids-uk",
    "samsung-smartthings-kr",
}


def now_utc_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def infer_priority(region: str) -> str:
    r = region.upper()
    if r in PRIMARY_REGIONS:
        return "primary"
    if r in SECONDARY_REGIONS:
        return "secondary"
    if r == "GLOBAL":
        return "global"
    return "excluded"


def infer_cadence(source_type: str, raw_cadence: str = "") -> str:
    c = raw_cadence.strip().lower()
    if c in {"daily", "weekly"}:
        return c
    return "daily" if source_type == "newsroom" else "weekly"


def infer_owner_role(source_type: str, raw_owner: str = "") -> str:
    o = raw_owner.strip().lower()
    if o:
        return o
    return DEFAULT_OWNER_BY_TYPE.get(source_type, "strategy")


def generate_id(target: str, region: str, url: str, existing_ids: set[str]) -> str:
    parsed = urlparse(url)
    host_part = re.sub(r"^www\.", "", parsed.netloc.lower()).split(".")[0]
    path_tokens = [t for t in re.split(r"[^a-z0-9]+", parsed.path.lower()) if t and len(t) > 1][:2]
    parts = [target.lower(), region.lower()]
    if host_part and host_part != target.lower():
        parts.append(host_part)
    parts.extend(path_tokens)
    base = re.sub(r"[^a-z0-9-]+", "-", "-".join(parts)).strip("-")[:48] or "source"
    candidate_id = base
    seq = 2
    while candidate_id in existing_ids:
        candidate_id = f"{base}-{seq}"
        seq += 1
    return candidate_id


def parse_registry_map(registry_path: Path) -> dict[str, dict[str, str]]:
    """Read existing verified entries from sources/registry.yaml keyed by id."""
    if not registry_path.exists():
        return {}
    by_id: dict[str, dict[str, str]] = {}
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
            if current and current.get("id"):
                by_id[current["id"]] = current
            current = {}
            kv = stripped[2:].strip()
            if ":" in kv:
                k, v = kv.split(":", 1)
                current[k.strip()] = v.strip().strip('"').strip("'")
        elif raw_line.startswith("    ") and current is not None and ":" in stripped:
            k, v = stripped.split(":", 1)
            current[k.strip()] = v.strip().strip('"').strip("'")
    if current and current.get("id"):
        by_id[current["id"]] = current
    return by_id


def read_csv_rows(csv_path: Path) -> list[dict[str, str]]:
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}. Run 'manage_sources.py export' first.")
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = []
        for raw in reader:
            cleaned = {col: (raw.get(col) or "").strip() for col in CSV_COLUMNS}
            if not any(cleaned.values()):
                continue
            rows.append(cleaned)
        return rows


def write_csv_rows(csv_path: Path, rows: list[dict[str, str]]) -> None:
    lines: list[str] = []
    import io

    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=CSV_COLUMNS, lineterminator="\n")
    writer.writeheader()
    for r in rows:
        writer.writerow({col: r.get(col, "") for col in CSV_COLUMNS})
    # Write UTF-8 with BOM so Microsoft Excel renders Korean cleanly
    atomic_write_text(csv_path, "\ufeff" + buf.getvalue(), backup=False)


def cmd_export(project_root: Path, force: bool) -> int:
    csv_path = project_root / "sources" / "sites.csv"
    if csv_path.exists() and not force:
        print(f"ERROR: {csv_path} already exists. Use --force to overwrite.", file=sys.stderr)
        return 1

    candidates_data = json.loads((project_root / "sources" / "candidates.json").read_text(encoding="utf-8"))
    reg_map = parse_registry_map(project_root / "sources" / "registry.yaml")
    verified_data = json.loads((project_root / "sources" / "verified.json").read_text(encoding="utf-8"))
    fail_map = {f["id"]: f for f in verified_data.get("failures", [])}

    rows: list[dict[str, str]] = []
    for c in candidates_data.get("candidates", []):
        cid = c["id"]
        jur = str(c["jurisdiction"]).upper()
        if jur in EXCLUDED_REGIONS:
            # Excluded CN audit samples stay in candidates.json / verified.json, not in active CSV
            continue
        reg_entry = reg_map.get(cid)
        fail_entry = fail_map.get(cid)
        is_disabled = cid in INITIAL_DISABLED_IDS
        if is_disabled:
            active = "N"
            status = "DISABLED"
        elif reg_entry:
            active = "Y"
            status = "OK"
        elif fail_entry:
            active = "Y"
            status = f"FAILED: {fail_entry.get('failure_reason', 'unreachable')}"
        else:
            active = "Y"
            status = "PENDING"

        rows.append(
            {
                "active": active,
                "id": cid,
                "target": c["competitor"],
                "region": jur,
                "source_type": c["source_type"],
                "cadence": c.get("cadence", infer_cadence(c["source_type"])),
                "url": c["url"],
                "title": (reg_entry or {}).get("title", ""),
                "notes": c.get("notes", ""),
                "country": c.get("country", ""),
                "primary": "Y" if c.get("primary", True) else "N",
                "owner_role": c.get("owner_role", infer_owner_role(c["source_type"])),
                "last_status": status,
            }
        )

    write_csv_rows(csv_path, rows)
    print(f"RESULT: OK — Exported {len(rows)} site(s) to {csv_path}")
    return 0


def sync_from_rows(
    project_root: Path,
    rows: list[dict[str, str]],
    *,
    reverify_all: bool = False,
    no_probe: bool = False,
    timeout: int = 25,
    workers: int = 8,
    dry_run: bool = False,
    skip_gates: bool = False,
) -> int:
    sources_dir = project_root / "sources"
    csv_path = sources_dir / "sites.csv"
    candidates_path = sources_dir / "candidates.json"
    registry_path = sources_dir / "registry.yaml"
    verified_path = sources_dir / "verified.json"
    contract_path = project_root / "watches" / "mx-family-experience.json"

    old_candidates_cfg = json.loads(candidates_path.read_text(encoding="utf-8"))
    old_cn_candidates = [
        c for c in old_candidates_cfg.get("candidates", []) if str(c.get("jurisdiction", "")).upper() in EXCLUDED_REGIONS
    ]
    old_verified = json.loads(verified_path.read_text(encoding="utf-8"))
    old_excluded = old_verified.get("excluded", [])
    old_fail_map = {f["id"]: f for f in old_verified.get("failures", [])}
    old_reg_map = parse_registry_map(registry_path)

    # Normalize & validate rows
    normalized_rows: list[dict[str, str]] = []
    seen_ids: set[str] = set()
    seen_active_urls: set[str] = set()
    errors: list[str] = []

    for idx, row in enumerate(rows, start=2):
        active = (row.get("active") or "Y").strip().upper()
        if active not in {"Y", "N"}:
            errors.append(f"Row {idx}: active must be Y or N (got {active!r})")
            continue
        target = row.get("target", "").strip().lower()
        region = row.get("region", "").strip().upper()
        source_type = row.get("source_type", "").strip().lower()
        url = row.get("url", "").strip()

        if target not in VALID_TARGETS:
            errors.append(f"Row {idx}: invalid target {target!r} (valid: {sorted(VALID_TARGETS)})")
        if region in EXCLUDED_REGIONS:
            errors.append(f"Row {idx}: region '{region}' is excluded (CN cannot be added)")
        elif region not in VALID_REGIONS:
            errors.append(f"Row {idx}: invalid region {region!r} (valid: {sorted(VALID_REGIONS)})")
        if source_type not in VALID_SOURCE_TYPES:
            errors.append(f"Row {idx}: invalid source_type {source_type!r} (valid: {sorted(VALID_SOURCE_TYPES)})")
        if not re.match(r"^https?://\S+", url):
            errors.append(f"Row {idx}: invalid URL {url!r}")

        cid = row.get("id", "").strip()
        if not cid:
            cid = generate_id(target or "src", region or "global", url, seen_ids)
        if cid in seen_ids:
            errors.append(f"Row {idx}: duplicate id {cid!r}")
        seen_ids.add(cid)

        norm_url = url.rstrip("/")
        if active == "Y":
            if norm_url in seen_active_urls:
                errors.append(f"Row {idx}: duplicate active URL {url!r}")
            seen_active_urls.add(norm_url)

        cadence = infer_cadence(source_type, row.get("cadence", ""))
        primary_flag = (row.get("primary") or ("N" if source_type == "journalism" else "Y")).strip().upper()
        owner_role = infer_owner_role(source_type, row.get("owner_role", ""))
        notes = row.get("notes", "").strip() or f"{target} {region} {source_type} 공식 출처."

        normalized_rows.append(
            {
                "active": active,
                "id": cid,
                "target": target,
                "region": region,
                "source_type": source_type,
                "cadence": cadence,
                "url": url,
                "title": row.get("title", "").strip(),
                "notes": notes,
                "country": row.get("country", "").strip().upper(),
                "primary": "Y" if primary_flag != "N" else "N",
                "owner_role": owner_role,
                "last_status": row.get("last_status", "").strip(),
            }
        )

    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    # Decide which active rows need live probing
    to_probe: list[dict[str, Any]] = []
    cached_passed: dict[str, dict[str, Any]] = {}
    cached_failed: dict[str, dict[str, Any]] = {}
    now_iso = now_utc_iso()

    def row_to_candidate(r: dict[str, str]) -> dict[str, Any]:
        cand: dict[str, Any] = {
            "id": r["id"],
            "competitor": r["target"],
            "source_type": r["source_type"],
            "jurisdiction": r["region"],
            "jurisdiction_priority": infer_priority(r["region"]),
            "url": r["url"],
            "cadence": r["cadence"],
            "primary": r["primary"] == "Y",
            "owner_role": r["owner_role"],
            "notes": r["notes"],
        }
        if r["country"]:
            cand["country"] = r["country"]
        return cand

    for r in normalized_rows:
        if r["active"] != "Y":
            r["last_status"] = "DISABLED"
            continue
        cid = r["id"]
        cand = row_to_candidate(r)
        prev_reg = old_reg_map.get(cid)
        same_url = prev_reg is not None and prev_reg.get("url", "").rstrip("/") == r["url"].rstrip("/")

        if not reverify_all and same_url:
            title = r["title"] or prev_reg.get("title", "")
            r["title"] = title
            r["last_status"] = "OK"
            cached_passed[cid] = {
                "id": cid,
                "url": r["url"],
                "title": title,
                "ok": True,
                "verified_at": prev_reg.get("verified_at", now_iso),
                "verification_method": prev_reg.get("verification_method", "curl"),
                "candidate": cand,
            }
        elif no_probe:
            # Offline/no-probe mode: keep previous failure if failed, otherwise accept with manual title
            prev_fail = old_fail_map.get(cid)
            if prev_fail and prev_fail.get("url", "").rstrip("/") == r["url"].rstrip("/"):
                r["last_status"] = f"FAILED: {prev_fail.get('failure_reason', 'unreachable')}"
                cached_failed[cid] = prev_fail
            else:
                title = r["title"] or r["notes"][:80] or r["url"]
                r["title"] = title
                r["last_status"] = "OK (unprobed)"
                cached_passed[cid] = {
                    "id": cid,
                    "url": r["url"],
                    "title": title,
                    "ok": True,
                    "verified_at": now_iso,
                    "verification_method": "manual_csv",
                    "candidate": cand,
                }
        else:
            to_probe.append(cand)

    probed_results: dict[str, dict[str, Any]] = {}
    if to_probe:
        print(f"Probing {len(to_probe)} URL(s) via curl...")
        with concurrent.futures.ThreadPoolExecutor(max_workers=min(workers, len(to_probe))) as pool:
            futs = [pool.submit(probe_url, c, timeout) for c in to_probe]
            for fut in concurrent.futures.as_completed(futs):
                res = fut.result()
                probed_results[res["id"]] = res

    passed: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    active_candidates: list[dict[str, Any]] = []

    for r in normalized_rows:
        if r["active"] != "Y":
            continue
        cid = r["id"]
        cand = row_to_candidate(r)
        active_candidates.append(cand)

        if cid in cached_passed:
            passed.append(cached_passed[cid])
        elif cid in cached_failed:
            failures.append(cached_failed[cid])
        elif cid in probed_results:
            res = probed_results[cid]
            if res["ok"]:
                r["title"] = res["title"]
                r["last_status"] = "OK"
                passed.append(res)
            else:
                r["last_status"] = f"FAILED: {res['failure_reason']}"
                failures.append(
                    {
                        "id": cid,
                        "competitor": r["target"],
                        "jurisdiction": r["region"],
                        "source_type": r["source_type"],
                        "url": r["url"],
                        "http_status": res["http_status"],
                        "body_bytes": res["body_bytes"],
                        "title": res["title"],
                        "failure_reason": res["failure_reason"],
                        "checked_at": res["verified_at"],
                    }
                )

    all_candidates = active_candidates + old_cn_candidates
    by_jur = dict(sorted(Counter(item["candidate"]["jurisdiction"] for item in passed).items()))
    by_comp = dict(sorted(Counter(item["candidate"]["competitor"] for item in passed).items()))
    by_type = dict(sorted(Counter(item["candidate"]["source_type"] for item in passed).items()))

    print(
        f"Sync summary: active_csv={len(active_candidates)}, passed={len(passed)}, "
        f"failures={len(failures)}, disabled={sum(1 for r in normalized_rows if r['active'] == 'N')}, "
        f"excluded_cn={len(old_excluded)}"
    )

    if dry_run:
        print("[DryRun] No files written.")
        return 0

    # 1. Write updated sources/sites.csv
    write_csv_rows(csv_path, normalized_rows)

    # 2. Write sources/candidates.json
    new_candidates_cfg = {
        "primary_jurisdictions": PRIMARY_REGIONS,
        "secondary_jurisdictions": SECONDARY_REGIONS,
        "excluded_jurisdictions": EXCLUDED_REGIONS,
        "candidates": all_candidates,
    }
    atomic_write_text(candidates_path, json.dumps(new_candidates_cfg, ensure_ascii=False, indent=2) + "\n", backup=False)

    # 3. Write sources/registry.yaml
    registry_text = render_registry_yaml(passed, now_iso, PRIMARY_REGIONS, SECONDARY_REGIONS, EXCLUDED_REGIONS)
    atomic_write_text(registry_path, registry_text, backup=False)

    # 4. Write sources/verified.json
    verified_summary = {
        "schema_version": 1,
        "generated_at": now_iso,
        "counts": {
            "candidates_total": len(all_candidates),
            "passed": len(passed),
            "failures": len(failures),
            "excluded": len(old_excluded),
            "invariant_check_ok": (len(passed) + len(failures) + len(old_excluded) == len(all_candidates)),
        },
        "by_jurisdiction_passed": by_jur,
        "by_competitor_passed": by_comp,
        "by_source_type_passed": by_type,
        "failures": failures,
        "excluded": old_excluded,
    }
    atomic_write_text(verified_path, json.dumps(verified_summary, ensure_ascii=False, indent=2) + "\n", backup=False)

    # 5. Synchronize watches/mx-family-experience.json counts atomically
    contract = json.loads(contract_path.read_text(encoding="utf-8"))
    contract["source_registry"]["total_sources"] = len(passed)
    contract["source_registry"]["by_jurisdiction"] = by_jur
    contract["source_registry"]["by_source_type"] = by_type
    contract["coverage_state"]["sources_total"] = len(passed)
    contract["coverage_state"]["sources_covered"] = len(passed)
    # Keep failure IDs synced with existing external non-registry gaps
    old_fail_ids = {f["id"] for f in old_verified.get("failures", [])}
    existing_gaps = contract.get("coverage_state", {}).get("coverage_gaps", [])
    external_gaps = [g for g in existing_gaps if g not in old_fail_ids]
    new_gaps = [f["id"] for f in failures] + [g for g in external_gaps if g not in {f["id"] for f in failures}]
    contract["coverage_state"]["coverage_gaps"] = new_gaps
    atomic_write_text(contract_path, json.dumps(contract, ensure_ascii=False, indent=2) + "\n", backup=False)

    # 6. Rebuild docs/index.html + run machine verification gates
    if not skip_gates:
        py = sys.executable
        cmds = [
            [py, str(SCRIPT_DIR / "build_dashboard.py"), "--project-root", str(project_root)],
            [
                py,
                str(SCRIPT_DIR / "verify_registry.py"),
                str(registry_path),
                "--exclude",
                "CN",
                "--jurisdictions",
                "KR,US,EU,UK,LATAM,SEA,MENA",
                "--contract",
                str(contract_path),
            ],
            [
                py,
                str(SCRIPT_DIR / "verify_watch_contract.py"),
                str(contract_path),
                "--registry",
                str(registry_path),
            ],
            [py, str(SCRIPT_DIR / "build_dashboard.py"), "--project-root", str(project_root), "--check"],
        ]
        for cmd in cmds:
            proc = subprocess.run(cmd, text=True, capture_output=True)
            if proc.stdout.strip():
                print(proc.stdout.strip())
            if proc.returncode != 0:
                if proc.stderr.strip():
                    print(proc.stderr.strip(), file=sys.stderr)
                print(f"ERROR: Verification command failed: {' '.join(cmd)}", file=sys.stderr)
                return proc.returncode

    print("RESULT: OK — Sources, contract, and dashboard synchronized.")
    return 0


def cmd_list(project_root: Path, args: argparse.Namespace) -> int:
    rows = read_csv_rows(project_root / "sources" / "sites.csv")
    filtered = []
    for r in rows:
        if not args.all and r["active"] != "Y":
            continue
        if args.target and r["target"].lower() != args.target.lower():
            continue
        if args.region and r["region"].upper() != args.region.upper():
            continue
        if args.cadence and r["cadence"].lower() != args.cadence.lower():
            continue
        filtered.append(r)

    print(f"Sites ({len(filtered)} matching):")
    for r in filtered:
        print(f"  [{r['active']}] {r['id']:38s} | {r['target']:10s} | {r['region']:6s} | {r['cadence']:6s} | {r['last_status']:8s} | {r['url']}")
    return 0


def cmd_add(project_root: Path, args: argparse.Namespace) -> int:
    rows = read_csv_rows(project_root / "sources" / "sites.csv")
    existing_ids = {r["id"] for r in rows}
    cid = args.id or generate_id(args.target, args.region, args.url, existing_ids)
    new_row = {
        "active": "Y",
        "id": cid,
        "target": args.target.lower(),
        "region": args.region.upper(),
        "source_type": args.type.lower(),
        "cadence": infer_cadence(args.type.lower(), args.cadence or ""),
        "url": args.url.strip(),
        "title": args.title or "",
        "notes": args.notes or f"{args.target} {args.region} {args.type} 공식 출처.",
        "country": (args.country or "").upper(),
        "primary": "N" if args.type.lower() == "journalism" else "Y",
        "owner_role": infer_owner_role(args.type.lower(), args.owner_role or ""),
        "last_status": "PENDING",
    }
    rows.append(new_row)
    print(f"Adding site: id={cid}, target={new_row['target']}, region={new_row['region']}, url={new_row['url']}")
    return sync_from_rows(
        project_root,
        rows,
        no_probe=args.no_probe,
        dry_run=args.dry_run,
    )


def cmd_remove(project_root: Path, args: argparse.Namespace) -> int:
    rows = read_csv_rows(project_root / "sources" / "sites.csv")
    key = args.identifier.strip().rstrip("/")
    matched_idx = [
        i for i, r in enumerate(rows) if r["id"] == key or r["url"].strip().rstrip("/") == key
    ]
    if not matched_idx:
        print(f"ERROR: No site matched id or URL: {args.identifier}", file=sys.stderr)
        return 1

    for idx in reversed(matched_idx):
        target_row = rows[idx]
        if args.disable:
            print(f"Disabling site: {target_row['id']} ({target_row['url']})")
            target_row["active"] = "N"
            target_row["last_status"] = "DISABLED"
        else:
            print(f"Removing site: {target_row['id']} ({target_row['url']})")
            rows.pop(idx)

    return sync_from_rows(
        project_root,
        rows,
        no_probe=True,
        dry_run=args.dry_run,
    )


def cmd_sync(project_root: Path, args: argparse.Namespace) -> int:
    rows = read_csv_rows(project_root / "sources" / "sites.csv")
    return sync_from_rows(
        project_root,
        rows,
        reverify_all=args.reverify_all,
        no_probe=args.no_probe,
        dry_run=args.dry_run,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Manage monitored sites via CLI or sources/sites.csv")
    parser.add_argument("--project-root", type=Path, default=SCRIPT_DIR.parent)
    sub = parser.add_subparsers(dest="command", required=True)

    p_exp = sub.add_parser("export", help="Export current registry/candidates to sources/sites.csv")
    p_exp.add_argument("--force", action="store_true", help="Overwrite existing sources/sites.csv")

    p_list = sub.add_parser("list", help="List monitored sites")
    p_list.add_argument("--target", help="Filter by target (apple, google, regulator, ...)")
    p_list.add_argument("--region", help="Filter by region (KR, US, EU, ...)")
    p_list.add_argument("--cadence", choices=["daily", "weekly"], help="Filter by cadence")
    p_list.add_argument("--all", action="store_true", help="Include disabled (active=N) sites")

    p_add = sub.add_parser("add", help="Add a new site and sync registry/contract/dashboard")
    p_add.add_argument("--url", required=True, help="Official site URL (https://...)")
    p_add.add_argument("--target", required=True, choices=sorted(VALID_TARGETS), help="Company or category")
    p_add.add_argument("--region", required=True, choices=sorted(VALID_REGIONS), help="Jurisdiction code")
    p_add.add_argument("--type", required=True, choices=sorted(VALID_SOURCE_TYPES), help="Source type")
    p_add.add_argument("--notes", default="", help="Short description")
    p_add.add_argument("--id", default="", help="Optional custom source ID")
    p_add.add_argument("--cadence", choices=["daily", "weekly"], default="", help="Override cadence")
    p_add.add_argument("--country", default="", help="Optional 2-letter country code")
    p_add.add_argument("--title", default="", help="Optional manual title (used with --no-probe)")
    p_add.add_argument("--owner-role", default="", help="Optional owner role")
    p_add.add_argument("--no-probe", action="store_true", help="Skip live HTTP curl probe (offline mode)")
    p_add.add_argument("--dry-run", action="store_true", help="Validate without writing files")

    p_rem = sub.add_parser("remove", help="Remove or disable a site by ID or URL")
    p_rem.add_argument("identifier", help="Source ID or exact URL to remove")
    p_rem.add_argument("--disable", action="store_true", help="Set active=N in sites.csv instead of deleting row")
    p_rem.add_argument("--dry-run", action="store_true", help="Preview without writing files")

    p_sync = sub.add_parser("sync", help="Sync edits made in sources/sites.csv to registry/contract/dashboard")
    p_sync.add_argument("--reverify-all", action="store_true", help="Re-probe all active URLs via curl")
    p_sync.add_argument("--no-probe", action="store_true", help="Skip live HTTP curl probes for new/failed URLs")
    p_sync.add_argument("--dry-run", action="store_true", help="Validate CSV without writing files")

    args = parser.parse_args(argv)
    project_root = args.project_root.resolve()

    if args.command == "export":
        return cmd_export(project_root, args.force)
    if args.command == "list":
        return cmd_list(project_root, args)
    if args.command == "add":
        return cmd_add(project_root, args)
    if args.command == "remove":
        return cmd_remove(project_root, args)
    if args.command == "sync":
        return cmd_sync(project_root, args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
