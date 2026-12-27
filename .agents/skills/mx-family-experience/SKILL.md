---
name: mx-family-experience
description: >-
  Run, maintain, and publish the MX Family Experience competitor intelligence
  pipeline (Apple, Google, Xiaomi, Huawei, and Samsung public docs across KR,
  US, EU, UK, LATAM, SEA, MENA; excluding CN). Use this skill whenever the user
  asks to run a daily/weekly intelligence sweep, update live competitor reports
  or changelog, add/remove/sync monitored sites in sources/sites.csv, rebuild
  the offline GitHub Enterprise Pages dashboard (docs/index.html), publish
  updates to GitHub Enterprise, or verify pipeline health on a new PC.
---

# MX Family Experience Intelligence Pipeline

Workspace-scoped operating runbook for the `mx-family-experience` competitor
intelligence repository. All commands run relative to the repository root with
Python 3 standard library only (zero third-party pip dependencies).

## Quick Orientation

- **Watch contract**: [watches/mx-family-experience.json](../../../watches/mx-family-experience.json)
- **Editable master site list (Excel CSV)**: [sources/sites.csv](../../../sources/sites.csv)
- **Verified source registry**: [sources/registry.yaml](../../../sources/registry.yaml) · [sources/verified.json](../../../sources/verified.json)
- **Live master reports (`live/`)**:
  - [live/latest-status.md](../../../live/latest-status.md) — `Executive Summary` (규제 및 아동·청소년 보호 전용)
  - [live/regulatory-matrix.md](../../../live/regulatory-matrix.md) — `경쟁사 규제대응 현황` (9개 축 + 역인덱스)
  - [live/regulation-tracker.md](../../../live/regulation-tracker.md) — `규제 트래커` (4개 글로벌 트래커 종합 · 삼성 제조사/서비스 하이라이트)
  - [live/service-benchmark.md](../../../live/service-benchmark.md) — `경쟁사 가족 서비스 BM` (S1~S7)
  - [live/promotions-marketing.md](../../../live/promotions-marketing.md) — `경쟁사 마케팅 BM`
- **Backup snapshots**: `live/history/YYYY-MM-DD-*.md`
- **Cumulative diff log**: [changelog/CHANGELOG.md](../../../changelog/CHANGELOG.md) & `changelog/YYYY-MM-DD-*.md`
- **GHE Pages offline dashboard**: [docs/index.html](../../../docs/index.html)
- **Detailed sweep prompt**: [prompts/04-weekly-tick.md](../../../prompts/04-weekly-tick.md)

---

## Hard Guardrails (Always Enforce)

1. **Public primary evidence only**: Only include facts verified by reading the
   actual source page. Never bypass logins, paywalls, `robots.txt`, CAPTCHAs,
   or Cloudflare/anti-bot challenges.
2. **Strict exclusions**:
   - **CN (China)** jurisdiction is completely excluded from active collection
     and report citations.
   - **Samsung Kids** (parent-device child mode) and **SmartThings** are
     excluded from all live reports and dashboard outputs.
3. **Executive Summary scope**: [live/latest-status.md](../../../live/latest-status.md)
   covers **regulation and child/minor protection only**. Section 4 must keep
   **1 regulation = 1 row** and **1 company = 1 column** (`Apple | Google | Xiaomi | Huawei | Samsung`),
   marking unconfirmed responses as `정보 미확인`.
4. **Clean executive formatting**:
   - Place each report's metadata block at the very bottom under `## 문서 정보`.
   - Separate verified facts from strategic opinions by section; do not insert
     inline `[해석]` tags in headings or body text (keep the single footnote
     line in `## 문서 정보`).
5. **Failure semantics & silence rule**: A failed/unreachable URL means
   *coverage unconfirmed*, not "no news" — never advance `last_cutoff` for
   failed sources. If 0 material events occur, do not create empty commits.

---

## Runbook 1: New PC Setup & Readiness Check

Run right after `git clone` on any new machine:

```powershell
python scripts/doctor.py
```

To register automated Windows Task Scheduler jobs (`Daily 09:00 KST` +
`Weekly Monday 09:00 KST` with GHE auto-publish):

```powershell
powershell -ExecutionPolicy Bypass -File scripts/register_windows_task.ps1 -PublishGhe -DryRun
powershell -ExecutionPolicy Bypass -File scripts/register_windows_task.ps1 -PublishGhe
```

---

## Runbook 2: Daily / Weekly Intelligence Sweep

Follow [prompts/04-weekly-tick.md](../../../prompts/04-weekly-tick.md):

1. Read `watches/mx-family-experience.json` (`last_cutoff`, `event_doc_routing`,
   `materiality_threshold`).
2. Sweep sources matching the mode (`Daily`: `cadence: daily` newsrooms &
   early-signal journalism; `Weekly`: all active sources in `sources/registry.yaml`,
   with a 48-hour overlap before `last_cutoff`).
3. Score candidate events against `materiality_threshold.include_rule`.
4. If **>= 1 material event**:
   - Back up every affected `live/*.md` to `live/history/YYYY-MM-DD-<filename>`.
   - Update affected `live/*.md` sections cleanly and keep body `[n]` citations
     matched 1:1 with `### Sources`.
   - Write `changelog/YYYY-MM-DD-{daily|weekly}.md` using
     [templates/changelog-template.md](../../../templates/changelog-template.md)
     and prepend a summary entry to `changelog/CHANGELOG.md`.
5. Update `watches/mx-family-experience.json` atomically via
   `python scripts/update_contract.py` (only advancing cutoff for covered sources).
6. Rebuild the dashboard and run all verification gates (Runbook 5).

---

## Runbook 3: Add, Remove, or Sync Monitored Sites

Edit [sources/sites.csv](../../../sources/sites.csv) in Excel (add rows or set
`active=N`), then sync everything in one command:

```powershell
python scripts/manage_sources.py sync
```

Or manage single sites directly from the CLI:

```powershell
# Add (auto-probes HTTP 200, updates CSV/registry/contract/dashboard, runs gates)
python scripts/manage_sources.py add --url "https://example.com/news" --target apple --region KR --type newsroom --notes "설명"

# Remove (or --disable to keep row with active=N)
python scripts/manage_sources.py remove <id-or-url>

# List active sites
python scripts/manage_sources.py list --cadence daily
```

---

## Runbook 4: Rebuild Dashboard & Publish to GitHub Enterprise

```powershell
# Rebuild offline GHE Pages dashboard
python scripts/build_dashboard.py

# Preview commit/push without modifying Git
powershell -ExecutionPolicy Bypass -File scripts/publish_ghe.ps1 -DryRun

# Verify gates, rebuild docs/index.html, commit (only if changed), and push
powershell -ExecutionPolicy Bypass -File scripts/publish_ghe.ps1 -Mode Manual
```

Authentication uses the host PC's SSH key or Windows Credential Manager. Never
store PATs or passwords inside repository files.

---

## Runbook 5: Mandatory Verification Gates

Run and confirm exit code `0` before finishing any substantive change:

```powershell
python scripts/verify_registry.py sources/registry.yaml --exclude CN --jurisdictions KR,US,EU,UK,LATAM,SEA,MENA --contract watches/mx-family-experience.json
python scripts/verify_watch_contract.py watches/mx-family-experience.json --registry sources/registry.yaml
python scripts/verify_citations.py --han --excluded-regex "제외|excluded|/cn/|zh_cn" --verified-json sources/verified.json live/*.md changelog/20*.md
python scripts/test_verifiers.py
python scripts/build_dashboard.py --check
```
