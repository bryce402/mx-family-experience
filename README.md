# MX Family Experience Intelligence Pipeline (`mx-family-experience`)

삼성전자 MX사업부 서비스 경험기획(아동·미성년자·가족 경험 담당)을 위한 경쟁사 인텔리전스 상시 수집·평가·현행화 파이프라인입니다.

---

## 개요

- **회사 / 사업부**: 삼성전자 / MX사업부 서비스 경험기획 (아동·미성년자·가족 경험 담당)
- **자사 제품·서비스**: Galaxy 스마트폰·태블릿·워치 및 삼성 서비스 (Samsung Account, Galaxy Watch for Kids, Galaxy Store 등; `Samsung Kids`·`SmartThings`는 보고서 배제)
- **대상 독자**: MX사업부 서비스 경험기획자 및 유관 임원·부서
- **파이프라인 식별자**: `mx-family-experience`
- **출력 언어**: `ko` (한국어)
- **정기 실행 주기**:
  - **일간 (`Daily`, 매일 `09:00 KST`)**: 뉴스룸·보도자료 및 조기 감지 전문 매체 (`daily` 17건)
  - **주간 (`Weekly`, 매주 월요일 `09:00 KST`)**: 나머지 전체 소스 (`weekly` 64건 포함 총 81건), 증분 시 48시간 검색 겹침 적용

## 목표 및 감시 범위

### 의사결정 대상
> **갤럭시 및 삼성 서비스에서 아동·미성년자 보호 규제에 맞춘 보호 플로우를 설계하고, 가족 사용자를 갤럭시 생태계에 락인(lock-in)시킬 수 있는 가족 경험·서비스 전략을 수립한다.**

### 감시 대상 (경쟁사 4사 + 자사 비교군 1사)
1. **Apple** (`apple`) — iOS/iPadOS/watchOS, Family Sharing, Screen Time, App Store, Apple One, Apple Watch For Your Kids, Communication Safety
2. **Google** (`google`) — Android, Google Family Link(`Ask Family Link`), Google Play(`Age Signals API`), Google One, YouTube Kids, Fitbit
3. **Xiaomi** (`xiaomi`) — HyperOS, Google Family Link 연동, Xiaomi Smart Kids Watch (`Xiaomi Kids App`)
4. **Huawei** (`huawei`) — HarmonyOS/EMUI, Digital Balance, AppGallery, HUAWEI WATCH KIDS 4 Pro (`HUAWEI FamCare`)
5. **Samsung** (`samsung`, 자사 공개 문서 기준) — Galaxy 스마트폰·태블릿·워치, Samsung Account(가족 그룹·자녀 계정), Galaxy Watch for Kids, Galaxy Store, 갤럭시 캠퍼스 *(보고서에서 `Samsung Kids`·`SmartThings` 배제)*

### 관할권 구분 및 제외 범위
- **주력 (`primary`)**: `KR`, `US`, `EU`, `UK`, `LATAM`
- **보조 (`secondary`)**: `SEA`, `MENA`
- **글로벌 (`global`)**: `GLOBAL`
- **제외 (`excluded`)**: `CN` (중국 완전 제외 — `sources/verified.json`의 `excluded`에만 기록, 수집 및 본문 인용 금지)

---

## 디렉터리 구조 (State / Diff / Backup 3단 구조)

```text
mx-family-experience/
├── README.md                        # 파이프라인 개요·구조·검증 방법
├── worklog.md                       # 구축·개편 작업 기록
├── live/                            # [State] 항상 최신 상태 유지 (새 정보 센싱 시 관련 파일만 백업 후 갱신)
│   ├── latest-status.md             # 종합 대시보드 (30초 요약 · 7개 권역 타임라인 · 5사 비교 · 사내 확인 슬롯)
│   ├── regulatory-matrix.md         # 규제·법령·대응 상세 (9개 축 매트릭스 + 역인덱스)
│   ├── service-benchmark.md         # 서비스·UX 딥다이브 (S1~S7 · 가족간 정보 공유 · 스코어카드 · 갭 체크리스트)
│   ├── promotions-marketing.md      # 가격·구독 번들·교육 할인·마케팅 포지셔닝
│   └── history/                     # [Backup] 변경 전 날짜별 백업 스냅숏 (2026-12-25 초기본 포함)
├── changelog/                       # [Diff] 시계열 변경 이력
│   ├── CHANGELOG.md                 # 누적 변경 타임라인 인덱스
│   └── 2026-12-25-initial.md        # 실행별 상세 변경 로그 (사실 · [해석] · 커버리지 공백 · 출처)
├── sources/
│   ├── sites.csv                    # 엑셀 편집용 마스터 사이트 목록 (추가·제거·비활성화 후 manage_sources.py sync)
│   ├── registry.yaml                # 도달 검증 통과 활성 소스 목록
│   ├── verified.json                # 검증 요약 + 실패(failures) + 제외(excluded) 기록
│   ├── verification-log.json        # 실제 요청 원시 로그
│   └── candidates.json              # 후보 URL 마스터
├── watches/
│   └── mx-family-experience.json    # 워치 계약 (범위·평가 규칙·cutoff·이벤트→문서 라우팅·실행 이력)
├── templates/
│   ├── live-status-template.md      # 상시 최신 대시보드 서식
│   └── changelog-template.md        # 실행별 변경 로그 서식
├── prompts/                         # 즉시 실행 프롬프트 4종 (01~04)
├── scripts/                         # 검증 3종 · 자체 테스트 · 도달 검증 · 대시보드 빌드 · GHE 게시 · Windows 스케줄러
├── docs/
│   └── index.html                   # GitHub Enterprise Pages용 오프라인 인터랙티브 대시보드 (자동 생성)
├── .agents/
│   └── skills/mx-family-experience/
│       └── SKILL.md                 # 워크스페이스 스킬 (다른 PC에서 git clone 즉시 에이전트 자동 인식)
├── .github/workflows/
│   └── verify.yml                   # GHE Actions CI 검증 워크플로 (레지스트리·계약·인용·대시보드 동기화)
└── tmp/                             # 임시 폴더 (작업 후 정리)
```

---

## 검증 방법 (기계 검증 게이트)

```powershell
# 1. 레지스트리 검증 + 계약 교차 검증
python scripts/verify_registry.py sources/registry.yaml --exclude CN --jurisdictions KR,US,EU,UK,LATAM,SEA,MENA --contract watches/mx-family-experience.json

# 2. 워치 계약 검증 + 레지스트리 교차 검증
python scripts/verify_watch_contract.py watches/mx-family-experience.json --registry sources/registry.yaml

# 3. 상시 최신 문서 4종 + 변경 로그 인용 무결성 검증
python scripts/verify_citations.py --han --excluded-regex "제외|excluded|/cn/|zh_cn" --verified-json sources/verified.json live/*.md changelog/2026-12-25-initial.md

# 4. 검증 스크립트 자체 음성 테스트
python scripts/test_verifiers.py

# 5. GHE Pages 대시보드 생성 및 동기화 검증
python scripts/build_dashboard.py
python scripts/build_dashboard.py --check
```

## 조사 사이트 추가·제거 방법

`sources/sites.csv`를 엑셀에서 직접 편집하거나 `scripts/manage_sources.py` CLI로 추가·제거하면 도달 검증·레지스트리·워치 계약·대시보드(`docs/index.html`)가 한 번에 동기화됩니다.

```powershell
# A. 엑셀(sources/sites.csv) 편집 후 일괄 반영 (행 추가 또는 active=N 변경)
python scripts/manage_sources.py sync

# B. CLI 한 줄로 사이트 추가 (자동 도달 검증 + 동기화 + 대시보드 재생성)
python scripts/manage_sources.py add --url "https://example.com/news" --target apple --region KR --type newsroom --notes "설명"

# C. CLI 한 줄로 사이트 제거 (행 삭제 또는 --disable로 비활성화만 처리)
python scripts/manage_sources.py remove <id-또는-url>
python scripts/manage_sources.py remove <id-또는-url> --disable

# D. 현재 활성 사이트 조회
python scripts/manage_sources.py list --target regulator
```

## GitHub Enterprise 연동 및 Pages 게시 가이드

사내 GitHub Enterprise(GHE) 저장소에 최신 버전(`live/`, `changelog/`, `docs/index.html`)을 자동 관리하고, **GHE Pages**로 임원·유관부서가 바로 열람할 수 있는 웹 대시보드를 게시합니다. (토큰/비밀번호는 코드에 저장하지 않으며, 사내 SSH 키 또는 Windows 자격 증명 관리자를 사용합니다.)

```powershell
# 1. 로컬 저장소 초기화 및 사내 GHE 원격 저장소 연결 (최초 1회)
git init -b main
git remote add origin https://<사내-GHE-도메인>/<조직>/mx-family-experience.git

# 2. 검증·대시보드 빌드·최초 커밋 및 푸시 (미리보기는 -DryRun 추가)
powershell -ExecutionPolicy Bypass -File scripts/publish_ghe.ps1 -DryRun
powershell -ExecutionPolicy Bypass -File scripts/publish_ghe.ps1 -Mode Manual
```

3. **GHE Pages 활성화 (최초 1회)**:
   - 사내 GHE 저장소 → **Settings → Pages → Build and deployment**
   - Source: `Deploy from a branch` / Branch: `main` / Folder: `/docs` 선택 후 저장
   - 이후 `docs/index.html`이 푸시될 때마다 사내 전용 URL이 최신 대시보드로 자동 갱신됩니다.

## 다른 PC에 설치·사용하기 (워크스페이스 스킬 포함)

저장소 안에 `.agents/skills/mx-family-experience/SKILL.md`가 포함되어 있고 모든 스크립트가 Python 3 표준 라이브러리 전용이므로, **다른 PC에서는 `git clone` 한 번만으로 설치가 끝납니다.** (별도 `pip install`이나 MCP 서버 설정 불필요)

```powershell
# 1. 사내 GHE 저장소 클론
git clone https://<사내-GHE-도메인>/<조직>/mx-family-experience.git
cd mx-family-experience

# 2. 새 PC 환경·파일·검증 게이트 일괄 점검
python scripts/doctor.py
```

- 클론한 폴더를 Antigravity(또는 `.agents/skills/`를 지원하는 에이전트) 워크스페이스로 열면 `mx-family-experience` 스킬이 자동 인식되어 정기 수집·사이트 관리·대시보드 빌드·GHE 게시를 바로 실행할 수 있습니다.
- 새 PC에서도 정기 자동 실행을 켜려면 아래 스케줄러 등록 명령을 한 번 실행하세요.

## Windows 작업 스케줄러 등록 안내

일간(매일 `09:00` 뉴스룸·보도자료) 및 주간(매주 월요일 `09:00` 전체 소스) 2개 작업을 등록합니다. `-PublishGhe` 스위치를 추가하면 변경 사항이 감지되었을 때만 자동으로 GHE에 커밋·푸시합니다(변경 없으면 빈 커밋을 만들지 않음).

```powershell
# 등록 미리보기 (DryRun, GHE 자동 게시 포함)
powershell -ExecutionPolicy Bypass -File scripts/register_windows_task.ps1 -PublishGhe -DryRun

# 실제 등록 (수집 + 대시보드 갱신 + GHE 자동 푸시)
powershell -ExecutionPolicy Bypass -File scripts/register_windows_task.ps1 -PublishGhe
```
