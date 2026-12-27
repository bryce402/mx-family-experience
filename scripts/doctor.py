#!/usr/bin/env python3
"""Cross-PC readiness check for the mx-family-experience intelligence pipeline.

Run right after cloning on a new machine:
    python scripts/doctor.py
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"


def run_cmd(cmd: list[str], cwd: Path = ROOT) -> tuple[int, str, str]:
    proc = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, encoding="utf-8", errors="replace")
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


def main() -> int:
    failures = 0
    warnings = 0

    print(f"=== MX Family Experience Doctor ({ROOT}) ===")

    # 1. Runtime binaries
    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    if sys.version_info >= (3, 10):
        print(f"[PASS] Python {py_ver} (stdlib only — no pip install required)")
    else:
        print(f"[FAIL] Python {py_ver} (< 3.10 required)")
        failures += 1

    for tool_name, candidates in [("git", ["git"]), ("curl", ["curl.exe", "curl"])]:
        found = next((shutil.which(c) for c in candidates if shutil.which(c)), None)
        if found:
            print(f"[PASS] {tool_name}: {found}")
        else:
            print(f"[WARN] {tool_name}: not found on PATH")
            warnings += 1

    # 2. Core files & workspace skill
    required_paths = [
        ".agents/skills/mx-family-experience/SKILL.md",
        "watches/mx-family-experience.json",
        "sources/registry.yaml",
        "sources/sites.csv",
        "sources/verified.json",
        "live/latest-status.md",
        "live/regulatory-matrix.md",
        "live/regulation-tracker.md",
        "live/service-benchmark.md",
        "live/promotions-marketing.md",
        "docs/index.html",
    ]
    missing = [rel for rel in required_paths if not (ROOT / rel).exists()]
    if not missing:
        print(f"[PASS] Required files & workspace skill ({len(required_paths)}/{len(required_paths)})")
    else:
        print(f"[FAIL] Missing required files: {', '.join(missing)}")
        failures += 1

    # 3. Git remote & identity check (advisory)
    if (ROOT / ".git").exists():
        rc, out, _ = run_cmd(["git", "remote", "-v"])
        if rc == 0 and out:
            first_remote = out.splitlines()[0]
            print(f"[PASS] Git remote configured: {first_remote}")
        else:
            print("[WARN] Git remote 'origin' not configured yet (run: git remote add origin <GHE_URL>)")
            warnings += 1

        rc_n, name_out, _ = run_cmd(["git", "config", "user.name"])
        rc_e, email_out, _ = run_cmd(["git", "config", "user.email"])
        if rc_n == 0 and name_out and rc_e == 0 and email_out:
            print(f"[PASS] Git author configured: {name_out} <{email_out}>")
        else:
            print("[WARN] Git user.name / user.email not configured yet")
            warnings += 1
    else:
        print("[WARN] .git directory not found (run: git init -b main)")
        warnings += 1

    # 4. Pipeline machine verification gates
    live_mds = sorted(str(p) for p in (ROOT / "live").glob("*.md"))
    changelog_mds = sorted(str(p) for p in (ROOT / "changelog").glob("20*.md"))
    gates = [
        (
            "verify_registry.py",
            [
                sys.executable,
                str(SCRIPTS / "verify_registry.py"),
                str(ROOT / "sources" / "registry.yaml"),
                "--exclude",
                "CN",
                "--jurisdictions",
                "KR,US,EU,UK,LATAM,SEA,MENA",
                "--contract",
                str(ROOT / "watches" / "mx-family-experience.json"),
            ],
        ),
        (
            "verify_watch_contract.py",
            [
                sys.executable,
                str(SCRIPTS / "verify_watch_contract.py"),
                str(ROOT / "watches" / "mx-family-experience.json"),
                "--registry",
                str(ROOT / "sources" / "registry.yaml"),
            ],
        ),
        (
            "verify_citations.py",
            [
                sys.executable,
                str(SCRIPTS / "verify_citations.py"),
                "--han",
                "--excluded-regex",
                "제외|excluded|/cn/|zh_cn",
                "--verified-json",
                str(ROOT / "sources" / "verified.json"),
                *live_mds,
                *changelog_mds,
            ],
        ),
        (
            "build_dashboard.py --check",
            [
                sys.executable,
                str(SCRIPTS / "build_dashboard.py"),
                "--project-root",
                str(ROOT),
                "--check",
            ],
        ),
    ]

    for label, cmd in gates:
        rc, out, err = run_cmd(cmd)
        if rc == 0:
            summary = out.splitlines()[-1] if out else "OK"
            print(f"[PASS] {label}: {summary}")
        else:
            print(f"[FAIL] {label} (exit={rc})")
            if out:
                print(f"       stdout: {out.splitlines()[-1]}")
            if err:
                print(f"       stderr: {err.splitlines()[-1]}")
            failures += 1

    print("-" * 56)
    if failures == 0:
        print(f"DOCTOR RESULT: READY (0 failures, {warnings} warning(s))")
        return 0
    print(f"DOCTOR RESULT: FAILED ({failures} failure(s), {warnings} warning(s))", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
