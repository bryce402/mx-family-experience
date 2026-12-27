#!/usr/bin/env python3
"""Atomically update the watch contract JSON with backup and permission preservation."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import stat
import sys
import tempfile
from pathlib import Path
from typing import Any

from verify_registry import load_yaml_file


def atomic_write_text(path: Path, content: str, backup: bool = True) -> Path | None:
    path.parent.mkdir(parents=True, exist_ok=True)
    orig_mode: int | None = None
    backup_path: Path | None = None

    if path.exists():
        orig_mode = stat.S_IMODE(path.stat().st_mode)
        if backup:
            stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            backup_path = path.with_name(f"{path.name}.bak-{stamp}")
            shutil.copy2(path, backup_path)

    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)
        os.replace(tmp_name, path)
        if orig_mode is not None:
            try:
                os.chmod(path, orig_mode)
            except OSError:
                pass
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise

    return backup_path


def sync_registry_counts(contract: dict[str, Any], registry_path: Path) -> None:
    reg = load_yaml_file(registry_path)
    sources = reg.get("sources", [])
    by_jur: dict[str, int] = {}
    by_type: dict[str, int] = {}
    for s in sources:
        j = str(s.get("jurisdiction", "")).upper()
        t = str(s.get("source_type", ""))
        if j:
            by_jur[j] = by_jur.get(j, 0) + 1
        if t:
            by_type[t] = by_type.get(t, 0) + 1

    sr = contract.setdefault("source_registry", {})
    sr["total_sources"] = len(sources)
    sr["by_jurisdiction"] = dict(sorted(by_jur.items()))
    sr["by_source_type"] = dict(sorted(by_type.items()))


def load_json_arg(raw: str) -> Any:
    if raw.startswith("@"):
        return json.loads(Path(raw[1:]).read_text(encoding="utf-8-sig"))
    return json.loads(raw)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Atomically update watch contract JSON.")
    parser.add_argument("contract", help="Path to watch contract JSON.")
    parser.add_argument("--sync-registry", default="", help="Sync source_registry counts from registry.yaml.")
    parser.add_argument("--set-cutoff", default="", help="Set last_cutoff ISO8601 UTC timestamp.")
    parser.add_argument("--coverage-state-json", default="", help="JSON string or @file path to replace coverage_state.")
    parser.add_argument("--run-record-json", default="", help="JSON string or @file path of a run_history entry to append.")
    parser.add_argument("--no-backup", action="store_true", help="Skip creating .bak timestamp copy.")
    args = parser.parse_args(argv)

    contract_path = Path(args.contract)
    data = json.loads(contract_path.read_text(encoding="utf-8"))

    if args.sync_registry:
        sync_registry_counts(data, Path(args.sync_registry))
    if args.set_cutoff:
        data["last_cutoff"] = args.set_cutoff
    if args.coverage_state_json:
        data["coverage_state"] = load_json_arg(args.coverage_state_json)
    if args.run_record_json:
        record = load_json_arg(args.run_record_json)
        data.setdefault("run_history", []).append(record)

    rendered = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    backup_path = atomic_write_text(contract_path, rendered, backup=not args.no_backup)
    print(f"Updated: {contract_path}")
    if backup_path:
        print(f"Backup:  {backup_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
