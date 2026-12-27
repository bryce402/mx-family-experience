# Worklog — `mx-family-safety`

이 파일은 경쟁사 인텔리전스 파이프라인(`mx-family-safety`)의 Phase별 구축 이력, 검증 결과, 다음 할 일을 기록합니다.

---

## 2026-12-25 — Stage 1 완료 (Phase 0~3 + 검증 스크립트 3종 + Windows 작업 스케줄러 스크립트)

### Phase 0 — 사전 정의 및 스캐폴드
- **한 일**:
  - 자리표시자 확정: 삼성전자 MX사업부 서비스 경험기획 / Galaxy 스마트폰·태블릿·워치 및 삼성 서비스 / 경쟁사 Google·Apple·Xiaomi·Huawei (+ 자사 비교군 Samsung 공개 문서 기준) / 주력 관할권 `KR, US, EU, UK, LATAM`, 보조 `SEA, MENA`, 글로벌 `GLOBAL`, 제외 `CN` (중국 완전 제외).
  - 프로젝트 루트(`C:\Users\Bryce\.gemini\antigravity\scratch\mx-family-safety`) 및 표준 디렉터리 생성, `README.md` 작성.
- **검증 결과**: 7개 인텔리전스 축, 의사결정 문장, 경쟁사 목록, 관할권 구분·제외 사유, 수집 경계 모두 `README.md`에 반영 완료.

### 검증 스크립트 3종 + 자체 음성 테스트 (지침서 7.1~7.2)
- **한 일**:
  - `scripts/verify_citations.py`, `scripts/verify_registry.py`, `scripts/verify_watch_contract.py` 작성 (Python 표준 라이브러리 전용).
  - `scripts/update_contract.py` (원자적 교체 + 백업 + 권한 복원), `scripts/verify_sources.py` (엄격 도달 검증 유틸리티) 작성.
  - `scripts/test_verifiers.py`로 양성/음성 케이스 10건 자체 검증 수행.
- **검증 결과**: `ALL SELF-TESTS PASSED` (10/10 통과).

### Phase 1 — 소스 레지스트리 구축 + 실제 도달 검증
- **한 일**:
  - 후보 URL 81건(5개사 + 7개 관할권 규제기관 + 저널리즘 + CN 제외 검증 샘플 2건)을 `scripts/verify_sources.py`로 실제 `curl.exe` 도달 검증.
  - 1차 검증에서 탐지된 삼성 한국 경로(`/kr/` → `/sec/`), KCC 리다이렉트(`/user.do`), US 법령 원문(eCFR 16 CFR Part 312), UK 정부 공식 모음(GOV.UK Online Safety Act) 보강 및 Huawei SPA JS 셸(`Document`) 필터링 규칙 추가 후 2차 검증 완료.
  - 산출물 생성: `sources/registry.yaml` (69건), `sources/verified.json` (통과 69 + 실패 10 + 제외 2 = 후보 81건, `invariant_check_ok: true`), `sources/verification-log.json`, `sources/candidates.json`.
- **검증 결과**: `verify_registry.py` 통과 (`Total sources: 69`, 중복 0, 필수 필드 누락 0, 제외 관할권 CN 포함 0, `RESULT: OK`).

### Phase 2 & 3 — 워치 계약 + 다이제스트 서식 + 프롬프트 팩 + Windows 스케줄러
- **한 일**:
  - `watches/mx-family-safety.json` 작성 (필수 키 15개 + 권장 키 7개, `last_cutoff: null`, `source_registry` 집계 실측치 69건 일치).
  - `templates/digest-template.md` 작성 (0~7장 8개 절 + 8장 출처 목록, 5장 커버리지 공백 비워둘 수 없음 규칙 명시).
  - 즉시 실행용 프롬프트 4종(`prompts/01~04*.md`) 및 Windows 작업 스케줄러 스크립트(`scripts/run_weekly_tick.ps1`, `scripts/register_windows_task.ps1`) 작성.
- **검증 결과**: `verify_watch_contract.py --registry sources/registry.yaml` 및 `register_windows_task.ps1 -DryRun` 통과 확인.

### 다음 할 일 (Stage 2 — Phase 4~8)
1. **Phase 4**: `baseline/mx-family-safety-baseline.md` (시점 동결 규제 지형 + 4사 1차 대응)
2. **Phase 5**: `baseline/mx-family-safety-matrix.md` (9개 규제 축 매트릭스 + 규제→대응 역인덱스)
3. **Phase 6**: `research/mx-family-safety-{services,promotions,marketing}.md` (자기완결 3종)
4. **Phase 7**: `research/mx-family-safety-deepdive.md` (S1~S7 기능 단위 분해 + 스코어카드 + 자사 갭 체크리스트)
5. **Phase 8**: 첫 실행 스윕(`digests/YYYY-MM-DD-digest.md`) 및 Windows 작업 스케줄러 실제 등록

---

## 2026-12-25 — Stage 2 완료 (Phase 4~8 전체 구축 및 전수 기계 검증 통과)

### 원문 열람 기반 증거 확보 (규칙 5 준수)
- **한 일**: 1차 공식 출처 72건 직접 HTTP 열람 → 67건 원문 본문 추출(Apple Developer Age Assurance, iOS 27 Screen Time, Family Sharing, Apple One, Apple Watch For Your Kids; Google Play Age Signals API, Ask Family Link, Gemini for Kids, Play Families Policies; Samsung US Account Family Group `ANS10002400`, Samsung Kids, SmartThings, Galaxy Campus; Xiaomi/Huawei 글로벌 프라이버시·지원 문서; US COPPA 90 FR 16918/eCFR, EU DSA 제28조 가이드라인, GOV.UK Online Safety Act, Brazil ECA Digital/ANPD, Singapore IMDA, Korea PIPC/KCC/GRAC, UAE TDRA, Saudi SDAIA). 작업 완료 후 `tmp/` 정리.

### Phase 4 — 기준선 조사 (`baseline/mx-family-safety-baseline.md`)
- **한 일**: `2026-12-25T01:51:00Z` 시점 동결 스냅숏 작성. 주력 5개(KR/US/EU/UK/LATAM) 상세 + 보조 2개(SEA/MENA) 압축 규제 지형 및 집행, 5사 1차 대응 및 비교 매트릭스, `[해석]` 시사점, 정보 미확인 항목, 독립 출처 47건.
- **검증 결과**: `verify_citations.py --han --excluded-regex ... --verified-json sources/verified.json` → `RESULT: OK`.

### Phase 5 — 규제 대응 매트릭스 (`baseline/mx-family-safety-matrix.md`)
- **한 일**: 9개 규제 축별 5사 대응 매트릭스 + 회사별 총괄 + 규제 → 대응 역인덱스 + 정보 미확인 항목 + 독립 출처 36건.
- **검증 결과**: `verify_citations.py` → `RESULT: OK`.

### Phase 6 — 서비스·프로모션·마케팅 조사 (자기완결 3종)
- **한 일**:
  - `research/mx-family-safety-services.md` (독립 출처 19건)
  - `research/mx-family-safety-promotions.md` (독립 출처 9건)
  - `research/mx-family-safety-marketing.md` (독립 출처 16건)
- **검증 결과**: 3종 모두 `verify_citations.py` → `RESULT: OK`.

### Phase 7 — 서비스 벤치마크 딥다이브 (`research/mx-family-safety-deepdive.md`)
- **한 일**: S1~S7 7개 축 × 5개 하위 절(기능 분해 매트릭스, 공개 문서 기반 실제 UX 흐름·단계·기본값, 강점/약점, 규제 정합성, 자사 관점 갭 `[해석]`), S3.1-B 가족간 정보 공유 서비스(`가족 전용` / `가족 외에도 사용 가능` 라벨링), 5개 루브릭 스코어카드 `[해석]`, P0/P1 자사 갭 체크리스트 `[해석]`, 독립 출처 25건.
- **검증 결과**: `verify_citations.py` → `RESULT: OK`.

### Phase 8 — 첫 실행 스윕 + 워치 계약 원자적 갱신
- **한 일**:
  - `digests/2026-12-25-digest.md` 생성 (0~8장 표준 구조, material 이벤트 10건, 5장 커버리지 공백 12건 명시, 6장 2차 헤드라인 단독 3건 관찰 중 분리, 독립 출처 25건).
  - `scripts/update_contract.py`로 `watches/mx-family-safety.json` 원자적 갱신 (`last_cutoff: "2026-12-25T01:51:12Z"`, `coverage_state` 및 `run_history` `first_full_sweep` 기록, 백업 `mx-family-safety.json.bak-20261225T024704Z` 생성).
- **검증 결과**:
  - `verify_citations.py` (7개 문서 일괄): `RESULT: OK` (`exit=0`)
  - `verify_registry.py` (`--expect-total 69 --exclude CN --contract ...`): `RESULT: OK` (`exit=0`)
  - `verify_watch_contract.py` (`--registry ...`): `RESULT: OK — 문제 없음` (`exit=0`)
  - `test_verifiers.py`: `ALL SELF-TESTS PASSED` (`exit=0`)
- **다음 할 일**: 사용자가 원하는 시점에 `powershell -ExecutionPolicy Bypass -File scripts/register_windows_task.ps1`로 Windows 작업 스케줄러 실제 등록 및 차주 월요일 `09:00 KST` 증분 실행(48시간 겹침) 운영 개시.

---

## 2026-12-25 — 상시 최신 경쟁사 현황서 (`live/latest-status.md`) 신설 및 주간 자동 갱신 연동

- **한 일**:
  - 핵심 공백 5개 영역의 1차 공식 원문 19건 추가 확보(EU 집행위 TikTok €19.1억 DSA 과징금 원문, 텍사스 법무부 Roblox $7,500만 합의 원문, 삼성 `Galaxy Watch for Kids` 미국 한정 공식 발표·Google Family Link 지원 문서, `HUAWEI WATCH KIDS 4 Pro`·UK `Digital Balance`, `Xiaomi Smart Kids Watch` 글로벌 공식 페이지, Google I/O 2026 AI 구독, 한국 법제처 만 14세 미만 기준·PIPC 2024.12 아동·청소년 안내서).
  - `templates/live-status-template.md` 및 단일 상시 최신 마스터 문서 `live/latest-status.md` (v1, 독립 출처 45건) 작성, 백업 아카이브 폴더 `live/history/` 생성.
  - `watches/mx-family-safety.json`(`live_status_doc`·`live_status_template`·`live_status_archive_dir`), `prompts/04-weekly-tick.md`(매주 틱 시 이전 버전 `live/history/` 백업 후 최신 변경분 자동 병합), `scripts/run_weekly_tick.ps1`(사후 검증 게이트에 `live/latest-status.md` 포함), `README.md` 업데이트. `tmp/` 정리.
- **검증 결과**:
  - `verify_citations.py` (8개 문서 일괄, `live/latest-status.md` 포함): `8/8 RESULT: OK` (`exit=0`)
  - `verify_registry.py` / `verify_watch_contract.py` / `run_weekly_tick.ps1` 구문 검사: 전부 `OK` (`exit=0`)

---

## 2026-12-25 — 수집 주기 개편 (뉴스룸·보도자료 매일 / 나머지 전체 주간)

- **한 일**:
  - `sources/registry.yaml`, `sources/candidates.json`, `scripts/verify_sources.py`의 `cadence`를 **`daily` 10건(`newsroom`) / `weekly` 59건(나머지 전체)**로 변경.
  - `watches/mx-family-safety.json`, `prompts/04-weekly-tick.md`, `scripts/run_weekly_tick.ps1`(`-Mode Daily|Weekly`), `scripts/register_windows_task.ps1`(일간 뉴스룸 + 주간 전체 2개 작업 등록), `README.md` 일괄 반영.
- **검증 결과**: `verify_registry.py` (`OK`), `verify_watch_contract.py` (`OK`), `register_windows_task.ps1 -DryRun` 및 PowerShell 구문 검사 (`오류 0건`).

---

## 2026-12-25 — 상시 최신 규제 대응 매트릭스 (`live/latest-regulatory-matrix.md`) 신설 및 자동 갱신 연동

- **한 일**:
  - `live/latest-regulatory-matrix.md` 신설 (기존 `baseline/mx-family-safety-matrix.md`는 2026-12-25 동결 기준선으로 보존하고, EU TikTok €19.1억 제재·텍사스 Roblox $7,500만 합의·한국 만 14세 미만 법령·PIPC 안내서·삼성/Huawei/Xiaomi 키즈 기기 사양을 반영한 9개 축 최신본, 독립 출처 48건).
  - `watches/mx-family-safety.json`, `prompts/04-weekly-tick.md`, `scripts/run_weekly_tick.ps1`, `README.md`에 `live/latest-regulatory-matrix.md` 자동 갱신·백업(`live/history/`)·검증 게이트 연동.
- **검증 결과**: `verify_citations.py` (`live/latest-regulatory-matrix.md` 48건, `live/latest-status.md` 45건), `verify_watch_contract.py`, `run_weekly_tick.ps1` 구문 검사 전부 `OK` (`exit=0`).

---

## 2026-12-26 — 프로젝트명 `mx-family-experience` 전환 및 State(`live/`) + Diff(`changelog/`) + Backup(`live/history/`) 구조 통합

- **한 일**:
  - 프로젝트 경로·식별자를 `mx-family-safety` → **`mx-family-experience`** (`C:\Users\Bryce\.gemini\antigravity\scratch\mx-family-experience`)로 이관.
  - 중복 문서(`baseline/`, `research/`, `digests/`)를 `live/history/2026-12-25-*.md`로 백업 아카이브하고, 중복 없는 **상시 최신 문서 4종(`live/`) + 변경 로그(`changelog/`)** 구조로 통합:
    - `live/latest-status.md` (45출처, 종합 대시보드)
    - `live/regulatory-matrix.md` (48출처, 9개 축 규제 대응 매트릭스 + 역인덱스)
    - `live/service-benchmark.md` (32출처, S1~S7 벤치마크 + 키즈 워치 전면 비교 + 가족간 정보 공유 + 스코어카드 + 체크리스트)
    - `live/promotions-marketing.md` (23출처, 가격·구독 번들·교육 할인·마케팅 포지셔닝 통합)
    - `changelog/CHANGELOG.md` + `changelog/2026-12-25-initial.md` (26출처) + `templates/changelog-template.md`
  - `watches/mx-family-experience.json`에 `event_doc_routing` 추가(새 이벤트 센싱 시 영향받는 `live/` 문서만 자동 백업·갱신).
  - `scripts/run_tick.ps1`, `scripts/register_windows_task.ps1`(`MX-Family-Experience-Daily-Newsroom` / `MX-Family-Experience-Weekly-Full`), `prompts/01~04*.md`, `README.md` 일괄 반영.
- **검증 결과**: `verify_citations.py` (5/5 `OK`), `verify_registry.py` (`OK`), `verify_watch_contract.py` (`OK`), `test_verifiers.py` (`10/10 PASS`), `register_windows_task.ps1 -DryRun` (`OK`), PowerShell 구문 오류 0건, 소스 잔여 `family-safety` 참조 0건.

---

## 2026-12-26 — 문서별 역할 경계 엄격 분리 및 중복 블록 4곳 제거

- **한 일**:
  - `live/latest-status.md`: 3장 회사별 장문 프로필·4장 P0/P1 상세·변경 이력 표·12건 공백 나열을 제거해 **순수 1페이지 대시보드**(160줄 → 114줄)로 다이어트.
  - `live/regulatory-matrix.md`, `live/service-benchmark.md`, `live/promotions-marketing.md`: 중복 `0장 변경 이력 표` 제거(`changelog/CHANGELOG.md` 단일 원본화), `service-benchmark.md` S3.1 가격 세부 숫자를 `promotions-marketing.md` 참조로 분리.
  - `templates/live-status-template.md`, `prompts/04-weekly-tick.md`에 중복 방지 규칙 반영.
- **검증 결과**: `verify_citations.py` (5/5 `RESULT: OK`), `verify_watch_contract.py` (`OK`).

---

## 2026-12-26 — `live/latest-status.md` 1장 규제 표 전면 개편 (규제별 1행 · 회사별 1열)

- **한 일**:
  - `live/latest-status.md` 1장을 **공개 예정 · 시행 전 · 최근 시행/집행** 범위의 개별 규제 **12개 행**(KR 1, US 연방/TX/CA/AL·UT·LA 4, EU DSA/EU KIDS Act 2, UK 1, BR 1, SG 1, ID 1, UAE 1)으로 분리하고, `핵심 요구사항 · 최근 집행 · 벌금` 전용 열과 **회사별 1열**(`Apple`, `Google`, `Xiaomi`, `Huawei`, `Samsung (공개)`)을 구성(미확인 대응은 `정보 미확인` 통일).
  - `templates/live-status-template.md`, `prompts/04-weekly-tick.md`에도 동일 규칙 반영.
- **검증 결과**: `verify_citations.py` (`live/latest-status.md` 46출처 `RESULT: OK`), `verify_watch_contract.py` (`OK`).

---

## 2026-12-26 — 사내 GitHub Enterprise(GHE) 버전 관리·자동 게시 및 Pages 대시보드 구축

- **한 일**:
  - `scripts/build_dashboard.py` 작성 (Python 표준 라이브러리 전용, 외부 CDN 0건) 및 `docs/index.html` 생성 (5개 탭: 최신 현황 대시보드·규제 대응 9축·서비스/UX 벤치마크·프로모션/마케팅·변경 이력, 12행 규제 표 권역/단계/회사 집중 필터, 검색, 클릭형 `[n]` 출처 점프, 사내 확인 체크리스트 로컬 저장).
  - `.gitignore`, `scripts/publish_ghe.ps1` (기계 검증 → `docs/index.html` 빌드 → 변경분 존재 시에만 커밋/푸시, 토큰 미저장, `-DryRun` 지원), `.github/workflows/verify.yml` (push/PR 시 검증 4종 + `build_dashboard.py --check` 실행) 추가.
  - `scripts/run_tick.ps1`, `scripts/register_windows_task.ps1`에 `docs/index.html` 자동 빌드 및 `-PublishGhe` 스위치를 연동하고 `README.md`에 GHE 연동·Pages 활성화 가이드를 반영.
- **검증 결과**: PowerShell AST 구문 오류 0건(3개 스크립트), `verify_registry.py` (`OK`), `verify_watch_contract.py` (`OK`), `verify_citations.py` (5/5 `OK`), `test_verifiers.py` (10/10 `PASS`), `build_dashboard.py --check` (`OK`, 240,526 chars, 5탭·12규제행·600인용·175출처·외부 CDN 0건), `publish_ghe.ps1 -DryRun` 및 `register_windows_task.ps1 -PublishGhe -DryRun` 통과.
