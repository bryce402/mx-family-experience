# MX Family & Minor Safety 규제 대응 매트릭스 (9개 축 + 역인덱스)

- **조사 기준 시점 (UTC / KST)**: `2026-12-25T01:51:00Z` / `2026-12-25 10:51 KST`
- **대상 조직 / 독자**: 삼성전자 MX사업부 서비스 경험기획 (아동·미성년자·가족 경험 담당)
- **목적**: 규제 조문 요약은 최소화하고 **경쟁사 4사(Google, Apple, Xiaomi, Huawei) 및 자사(Samsung 공개 문서 기준)가 9개 규제 축에 실제로 어떻게 기술·정책·UX로 대응하는지**를 비교한다.
- **관할권 범위**: 주력(`KR, US, EU, UK, LATAM`) / 보조(`SEA, MENA`) / 글로벌(`GLOBAL`) / 제외(`CN` — 본문 인용 완전 금지)
- **작성 규칙**: 모든 사실 주장은 원문 열람 1차 출처에 근거하며, 해석에는 `[해석]`을 표기하고 확인 불가 셀은 빈 칸 없이 `정보 미확인 (사유: ...)`으로 채운다.

---

## 1. 9개 규제 축별 경쟁사 대응 매트릭스

### 축 1. 연령 확인·연령 보증 (Age Assurance)
> **규제 요약**: 브라질 ECA Digital(제9·12조), 미국 주별 법안(TX·CA 등), 영국 OSA, EU DSA 가이드라인은 단순 자기신고를 배제하고 프라이버시 보호형 연령 보증 및 OS·앱스토어 연령 신호 API를 요구한다 [1][2][3][4].

| 회사 | 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | `Google Play Age Signals API`를 브라질에 우선 출시 후 호주·캐나다·글로벌로 확대; 생년월일 대신 연령대(예: 16~17세)를 앱과 공유하며 Family Link에서 중앙 관리(기본 비공유) [5]. 혼합 연령 앱에는 중립적 연령 화면 요구 [6]. |
| **Apple** | `Declared Age Range API`(iOS 26~27) 제공. 텍사스(2026-06-04)·캘리포니아(2027-01-01) 신규 18세 미만 계정은 보호자 연령 확인 및 자동 연령 범주 공유, 브라질은 동의 기반 공유 [4]. iOS 26.5부터 확인 수단(신용카드/ID)을 숨기고 단일 `confirmed` 값만 반환 [4]. 한국은 Ask to Buy 승인 후 별도 연령 확인 안내 [7]. |
| **Xiaomi** | 글로벌 지원 문서 기준 단말 보호자 통제는 Google 계정·Family Link 연동에 의존하며, 자체 OS 연령 보증 API는 확인되지 않음 [8]. |
| **Huawei** | AppGallery 개발자 포털을 운영하나, 세부 연령 보증 API·연령 확인 기술 문서는 `정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인)` [9]. |
| **Samsung *(공개)*** | 미국 지원 문서 기준 13세 미만 자녀 계정 생성 시 보호자 신용카드 보안코드 확인을 요구하나, 개발자용 OS·Galaxy Store 연령 신호 API 공개 문서는 `정보 미확인 (사유: 1차 출처 미확보)` [10]. |

### 축 2. 보호자 동의 획득·철회·재동의
> **규제 요약**: 미국 COPPA(16 CFR Part 312), 텍사스·캘리포니아 주법, 브라질 ECA Digital(제24조)은 검증 가능한 보호자 동의, 중대 변경 시 재동의 및 동의 철회 경로를 요구한다 [4][11][12].

| 회사 | 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Family Link를 통해 13세 미만(국가별 기준 상이) 자녀 계정 생성 및 기존 계정 감독 추가, 앱 다운로드·결제 승인(Play 결제 기준) 및 Gemini 앱 옵트인 동의·언제든 철회 제공 [13][14]. |
| **Apple** | 13세 미만(법정 지역은 18세 미만) Family Sharing 가입 및 성인 확인 필수 [4][15]. `PermissionKit`의 `Significant Change API`(iOS 26.2+)로 앱 중대 변경 시 보호자 재동의 요청, 동의 철회 시 앱 실행 차단 및 서버 알림(`RESCIND_CONSENT`) 전송 [4]. `Ask to Buy`로 다운로드·인앱결제 승인 [7]. |
| **Xiaomi** | 자녀 기기 설정 중 보호자 Google 계정 로그인·비밀번호 확인·자녀 비밀번호 확인 단계를 거쳐 감독 연결하며, `About Supervision`에서 감독 중단 가능 [8]. |
| **Huawei** | 글로벌 개인정보처리방침에 미성년자 개인정보 처리 조항을 두나, 구체적 보호자 동의 획득·철회·재동의 UX 문서는 `정보 미확인 (사유: 1차 출처 미확보)` [16]. |
| **Samsung *(공개)*** | 13세 미만 자녀 계정 생성 시 `Child Privacy Disclosure to Parents` 동의 + 신용카드 보안코드 검증 + 자녀 이메일 인증코드 확인 + 보호자 PIN 설정 필수 [10]. 앱 허용은 `Ask in message`/`Ask in person`으로 승인·해제 가능하나 중대 변경 재동의 API는 `정보 미확인 (사유: 1차 출처 미확보)` [10]. |

### 축 3. 아동 데이터 수집·보관·삭제
> **규제 요약**: COPPA 개정(2025-04-22 공포)과 EU/브라질 규제는 아동 개인정보(식별자 포함) 최소화, 보유 기간 제한, 삭제·열람 권리를 강화하고 있다 [1][2][11].

| 회사 | 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Play Families 정책으로 아동 전용 앱의 AAID·SIM/Build Serial·BSSID·MAC·SSID·IMEI·IMSI 전송 금지, API 33+ `AD_ID` 권한 요청 금지, 정밀 위치 수집 금지 [6]. Gemini 13세 미만 계정은 활동 보관(`Keep Activity`) 미지원 [14]. |
| **Apple** | `Declared Age Range API`에서 실제 생년월일을 노출하지 않고 연령 범주만 전달하며, iOS 26.5+에서 확인 수단 메타데이터까지 최소화 [4]. Screen Time 내 앱별 카메라·계정·캘린더 등 프라이버시 권한 제한 제공 [17]. |
| **Xiaomi** | 글로벌 개인정보처리방침(12절)에 미성년자 개인정보 보호 조항을 두며, 위치 권한은 `Settings > Apps > Permissions > Location`에서 앱별 제한 가능 [18]. 아동 전용 데이터 보관·삭제 세부 UX는 `정보 미확인 (사유: 1차 출처 미확보)`. |
| **Huawei** | 글로벌 개인정보처리방침에 미성년자 개인정보 처리 항목 및 데이터 주체 권리 행사 경로(`Privacy Questions`)를 명시 [16]. |
| **Samsung *(공개)*** | 가족 그룹에서 성인 삭제는 기기 설정에서 가능하나, 자녀 계정 삭제는 웹 브라우저(`account.samsung.com`)에서 자녀 계정으로 직접 로그인해 `Profile > Manage Samsung account > Delete account` 절차를 밟도록 안내 [10]. |

### 축 4. 광고·프로파일링 제한
> **규제 요약**: EU DSA, 브라질 ECA Digital(제22조), 미국 COPPA는 미성년자 대상 행동 프로파일링 기반 맞춤형 광고를 금지한다 [1][2][11].

| 회사 | 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Play Families 정책에서 아동 대상 앱의 맞춤형 광고(personalized advertising)를 전면 금지하고, Google Play 인증 광고 SDK만 허용하며, 성인용·도박·폭력 광고 노출을 금지 [6]. |
| **Apple** | App Store Review Guidelines 및 Kids 카테고리 정책으로 11세 이하 대상 앱에 강화된 프라이버시·안전 기준 적용 [19][20]. Apple 자체 광고 타깃 제한 세부 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |
| **Xiaomi** | 글로벌 개인정보처리방침에 개인화·광고 식별자(GAID/OAID 등) 처리 내역을 기재하나, 미성년자 계정 대상 광고 프로파일링 자동 차단 사양은 `정보 미확인 (사유: 1차 출처 미확보)` [18]. |
| **Huawei** | 글로벌 개인정보처리방침에 AI 학습 시 개인 프로파일 미구축 원칙을 명시하나, 미성년자 광고 프로파일링 차단 세부 기준은 `정보 미확인 (사유: 1차 출처 미확보)` [16]. |
| **Samsung *(공개)*** | `Samsung Kids`는 허용된 앱·콘텐츠만 노출하는 샌드박스 환경을 제공하나 [21], 삼성 서비스 전반의 미성년자 계정 광고 프로파일링 차단 정책 원문은 `정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: privacy.samsung.com SPA 본문 미추출)`. |

### 축 5. 중독적 설계·스크린타임
> **규제 요약**: EU DSA 가이드라인(스트릭·자동재생·푸시 기본 비활성화)과 브라질 ECA Digital(제17조)은 과도한 사용 억제 도구와 보호 기본값을 요구한다 [1][2].

| 회사 | 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Family Link에서 일일 기기 사용 시간 제한, 요일별 스케줄, 취침·수업 시간(School Time), 앱별 사용 제한, 보너스 시간 부여, 원격 잠금 제공 [13][22]. `Ask Family Link`로 자연어 제어 추가 [22]. |
| **Apple** | iOS 27 Screen Time에서 카테고리별 일일 예산(`Time Allowances` + 임상·아동발달 연구 기반 연령별 가이드), 등교 전·수업 중·하교 후 루틴(`Screen Time Schedules`), 식사 시간 즉시 일시정지, 근시 예방 `Screen Distance`(아동 기본 활성화), Apple Watch `Schooltime` 제공 [17][19][23]. |
| **Xiaomi** | 단말 `Digital Health and Parental Controls`에서 일일/주간 총 사용 시간, 앱별 사용 시간, 휴식·수업 시간 잠금을 Family Link 연동으로 제공 [8]. |
| **Huawei** | 글로벌 Digital Balance 및 취침/스크린타임 세부 지원 문서는 `정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인)`. |
| **Samsung *(공개)*** | `Samsung Kids` 내에서 일일 놀이시간 제한 및 사용 활동 리포트를 제공하며 [21], 일반 Android/One UI 단말 스크린타임은 Google Family Link 또는 Samsung Account 허용 앱·콘텐츠 통제와 병행 [10]. |

### 축 6. 앱스토어 연령 등급·심사 정책
> **규제 요약**: 싱가포르 IMDA 앱 유통 서비스 실행규범, 브라질 ECA Digital(제12조)·ClassInd, 한국 GRAC는 앱스토어 차원의 연령 등급 심사 및 미성년자 다운로드 차단을 요구한다 [1][24][25][26].

| 회사 | 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Play Console `Target Audience and Content` 선언 + IARC 콘텐츠 등급 설문 의무화 + `Teacher Approved` 프로그램 운영 + 소셜 앱의 온라인 안전 안내 및 개인정보 교환 전 성인 인증 의무화 + 익명 채팅 앱의 아동 타깃 금지 [6][27]. |
| **Apple** | App Review Guidelines(Safety·Kids 카테고리 11세 이하 큐레이션) 운영 [19][20]. iOS 26+에서 등급 초과 앱에 대한 자녀의 `app exception request`와 보호자 승인·철회 기능 제공 [7][17]. EU에서는 미등급(Unrated) 앱 차단 및 대체 앱 유통 설치 제어 지원 [17]. |
| **Xiaomi** | 글로벌 GetApps의 연령 등급·아동 심사 기준 공개 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |
| **Huawei** | AppGallery 개발자 포털을 운영하나, 연령 등급 표준 문서(`doc/app/50125`)는 SPA JS 셸로 직접 본문 확인 불가 → `정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인)` [9]. |
| **Samsung *(공개)*** | Galaxy Store 개발자 포털을 운영하며 [28], Samsung Account 보호자 통제에서 앱·게임 연령 등급 제한 및 다운로드·구매 승인 설정을 제공 [10]. 세부 Galaxy Store 아동 심사 가이드라인 원문은 `정보 미확인 (사유: 1차 출처 미확보)`. |

### 축 7. AI 기능의 미성년자 보호
> **규제 요약**: EU DSA 가이드라인은 플랫폼 내장 AI 챗봇의 안전장치를 권고하며, 브라질 ANPD는 2026년 8월부터 생성형 AI 도구로 미성년자 보호 점검을 확대했다 [1][2].

| 회사 | 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | 13세 미만 Gemini 앱 접근은 부모 Family Link 옵트인 필수(`Controls > Gemini > Gemini Apps`), 최초 활성화 시 보호자 이메일 통보, 미성년자 추가 필터(인간 사칭·감정 표현·유해 역할극 차단), `Keep Activity`·`Hey Google`·`Voice Match` 미지원, EEA·스위스·UK 감독 계정 미제공 [14]. `Ask Family Link` 데이터는 AI 학습 미사용 명시 [22]. |
| **Apple** | Screen Time `Content & Privacy Restrictions > Siri`에서 `Writing Assistance`, `Image Creation` 등 Apple Intelligence 기능별 허용/차단 제공 [17]. `Siri AI`는 13세 미만에서 제한된 설정으로 제공되며 EU(iOS·iPadOS·watchOS)에서는 초기 미제공 [29]. App Review Guidelines에서 AI 콘텐츠 생성 앱에도 남용 방지 의무를 적용 [20]. |
| **Xiaomi** | HyperOS 4 글로벌 공식 페이지 및 프라이버시 정책에서 미성년자 전용 AI 안전 필터 사양은 `정보 미확인 (사유: 해당 지역 문서 없음)` [18][30]. |
| **Huawei** | 글로벌 개인정보처리방침에서 AI 학습용 공개 웹 데이터 수집 시 개인정보 탐지·제거 및 관할권별 거부권을 명시하나, 미성년자용 생성형 AI 기능 보호 사양은 `정보 미확인 (사유: 1차 출처 미확보)` [16]. |
| **Samsung *(공개)*** | Galaxy AI 기능에 대한 미성년자 계정별 차단·연령 제한 세부 공개 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |

### 축 8. 지역별 차등 적용
> **규제 요약**: 법정 디지털 동의 연령(13~18세), 앱스토어 의무, AI 허용 범위가 관할권마다 다르므로 지역 기반 동적 정책 분기가 필수적이다 [1][4][14].

| 회사 | 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Gemini 감독 계정은 EEA·스위스·UK 미제공 [14]; Play Age Signals API는 브라질 선출시 후 호주·캐나다·글로벌 순차 확대 [5]; Ask Family Link는 미국 영어 선출시 [22]; Play Families는 지역별 적합 콘텐츠에 한한 제한 배포(limited regions) 허용 [6]. |
| **Apple** | `AgeRangeService.requiredRegulatoryFeatures`(iOS 26.4+)로 위치·계정 기반 지역별 법정 요건 자동 판별 [4]. TX(2026-06-04), CA(2027-01-01), BR(iOS 27.1+), ID/UAE(예정), AL(보류), EU(대체 앱 유통·Siri AI 초기 미제공·미등급 앱 차단), KR(Ask to Buy 후 연령 확인, Apple Watch For Your Kids 미지원) 등 초정밀 지역 분기 [4][7][17][23][29]. |
| **Xiaomi** | 국가별 커머스 사이트(KR·UK·MX·SG·AE)를 운영하나 보호자 통제 기능의 관할권별 차등 적용 문서는 `정보 미확인 (사유: 글로벌 문서만 존재)` [8]. |
| **Huawei** | 국가별 소비자 사이트(SG·AE·LATAM)를 운영하나 관할권별 미성년자 규제 차등 적용 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |
| **Samsung *(공개)*** | Samsung Kids는 국가·디바이스·업데이트 시기에 따라 기능 상이함을 명시하고, SmartThings 홈 인사이트 일부 기능은 한국·미국 한정 [21][31]. 관할권별 자녀 계정 규제 차등 적용 정책 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |

### 축 9. 규제기관 협력·컴플라이언스 조직
> **규제 요약**: EU DSA 위험평가·조정자 협력, 브라질 ANPD 모니터링(37개사) 및 반기 투명성 보고, 영국 Ofcom 코드 준수가 상시 컴플라이언스 체계를 요구한다 [1][2][3].

| 회사 | 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Safety Center 및 Play Console 정책 센터를 통해 COPPA·GDPR 준수 프레임워크를 공개하고, 교사 승인(Teacher Approved) 등 외부 전문가 협업 프로그램 운영 [6][32]. |
| **Apple** | Child Safety 페이지에 임상·아동발달 전문가 연구 기반(`Expert Endorsed`) 가이드를 반영하고, Developer Support 전용 연령 보증 허브와 Sandbox 테스트 환경을 제공 [4][19]. |
| **Xiaomi** | `Xiaomi Trust Center`를 통해 보안·프라이버시·컴플라이언스 거버넌스 포털 운영 [33]. 아동 안전 전담 조직 규모는 `정보 미확인 (사유: 1차 출처 미확보)`. |
| **Huawei** | `Huawei Trust Center`를 통해 보안·프라이버시 신뢰 센터 운영 [34]. 아동 안전 전담 조직 세부 사항은 `정보 미확인 (사유: 1차 출처 미확보)`. |
| **Samsung *(공개)*** | SmartThings의 ISO/IEC 27001:2022 인증(2024년 7월) 및 Knox Matrix 보안 체계를 공개하고 있으나 [31], 아동·미성년자 규제 전담 컴플라이언스 조직 공개 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |

---

## 2. 회사별 규제 대응 총괄

| 회사 | 강점 축 | 상대적 공백·확인 한계 |
|---|---|---|
| **Apple** | 축 1(연령 보증 API), 축 2(재동의·철회), 축 5(iOS 27 Screen Time), 축 7(Siri/AI 통제), 축 8(초정밀 지역 분기) [4][17] | 한국 등 일부 국가에서 Apple Watch For Your Kids 미지원 [23]; Apple 기기 생태계 종속 |
| **Google** | 축 1(Play Age Signals API), 축 3·4(Play Families 식별자·맞춤광고 차단), 축 5(Ask Family Link AI 제어), 축 7(Gemini 미성년자 필터) [5][6][14][22] | iOS 자녀 기기 감독 불가 [13]; EEA·UK 감독 계정 Gemini 미제공 [14] |
| **Xiaomi** | Android/Google Family Link 기본 연동으로 기본 스크린타임·앱 통제 확보 [8] | 자체 OS 연령 보증·AI 미성년자 보호·지역별 차등 규제 문서 부재 [8][30] |
| **Huawei** | 글로벌 개인정보방침 내 AI 학습 거부권·개인정보 제거 명시 [16] | GMS/Family Link 부재 환경에서의 글로벌 보호자 통제·AppGallery 연령 기준 공개 문서 접근성 저하 |
| **Samsung *(공개)*** | Samsung Account 가족 그룹·One UI 9.0 전체 앱 허용 제어·Samsung Kids 샌드박스 [10][21] | 자체 OS/Galaxy Store 연령 신호 API, 13~17세 자동 기본 보호, Galaxy AI 미성년자 통제, 비삼성 보호자 원격 제어 공개 사양 미확인 [10] |

---

## 3. 규제 → 대응 역인덱스

| 규제·법령 (관할권) | 핵심 법적 의무 | 경쟁사 확인 대응 |
|---|---|---|
| **미국 주별 앱스토어 연령 보증법** (TX 2026-06-04, CA 2027-01-01 등) [4] | 18세 미만 연령 확인, 가족 그룹 연결, 연령 범주 API, 중대 변경 재동의, 동의 철회 | **Apple**: `Declared Age Range API` + `PermissionKit(Significant Change)` + `RESCIND_CONSENT` [4] / **Google**: `Play Age Signals API` 글로벌 확대 [5] |
| **미국 연방 COPPA 개정** (16 CFR Part 312, 2025-06-23 발효) [11][12] | 검증 가능한 보호자 동의, 제3자 공유·아동 식별자 통제, 보유·삭제 정책 | **Google**: Play Families 정책(AAID 등 식별자 차단·인증 SDK·중립 연령 화면) [6] / **Samsung**: 13세 미만 신용카드 보안코드 확인 [10] |
| **브라질 ECA Digital** (법률 제15,211/2025호, 2026-03-17 발효) [1][35] | OS·앱스토어 연령 신호 API(제12조), 자기신고 금지, 16세 이하 보호자 연결, 루트박스·맞춤광고 금지 | **Google**: 브라질 최초 `Play Age Signals API` 배포 [5] / **Apple**: 브라질 `Declared Age Range API`(iOS 27.1+) 지원 [4] |
| **EU DSA 제28조 미성년자 보호 가이드라인** (2025-07-14) [2] | 기본 비공개·과도한 사용 유도 비활성화·AI 챗봇 안전장치·연령 보증 블루프린트 | **Google**: EEA/UK 감독 계정 Gemini 미제공 + 추가 안전 필터 [14] / **Apple**: EU Siri AI 초기 미제공·미등급 앱 차단·대체 스토어 통제 [17][29] |
| **영국 Online Safety Act** (아동 보호 의무 발효) [3] | 18세 미만 유해 콘텐츠 차단용 신뢰형 연령 확인, 낯선 성인 DM 차단 | **Apple**: `Communication Safety`(노출·잔혹·폭력 탐지) + `Allowed Contacts`(신규 연락처 승인 필수) [17][19] / **Google**: UK 감독 계정 Gemini 미제공 [14] |
| **싱가포르 IMDA 앱 유통 서비스 실행규범** (2025-01-15) [24] | 지정 앱스토어의 미성년자 유해 앱 차단 및 연령 보증 | **Google·Apple**: 스토어 연령 등급 제한 + 보호자 다운로드 승인(`Ask to Buy` / Play 승인) + 연령 신호 API 확대 [4][5][7][13] |
| **한국 PIPC·GRAC·연령 확인 요건** (KR) [7][26][36] | 아동·청소년 개인정보 보호 및 연령 등급·연령 확인 준수 | **Apple**: 한국 Ask to Buy 승인 후 추가 연령 확인 프로세스 분기 [7] / **Google**: 한국어 Family Link 및 IARC/GRAC 연동 등급 체계 [27] |

[해석] 역인덱스가 보여주듯 2025~2026년의 모든 핵심 규제는 **단일 글로벌 기능**이 아니라 **"관할권별 정책 엔진 + OS/스토어 연령 신호 API + 보호자 승인/철회 루프"**라는 공통 아키텍처로 귀결되고 있다. 삼성 MX사업부도 개별 국가 대응을 하드코딩하기보다, Apple의 `requiredRegulatoryFeatures`와 같은 지역별 규제 플래그 아키텍처를 Samsung Account와 Galaxy Store에 도입할 필요가 있다.

---

## 4. 정보 미확인 항목

- **Xiaomi·Huawei·Samsung의 자체 OS 연령 신호 API 및 Galaxy AI/HyperOS AI 미성년자 통제 사양**: 정보 미확인 (사유: 1차 출처 미확보)
- **Huawei AppGallery 연령 등급 기준 및 글로벌 Digital Balance 세부 설정**: 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인)
- **Samsung 개인정보처리방침 포털(`privacy.samsung.com`) 내 미성년자 광고 프로파일링 세부 조항**: 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: SPA 본문 미추출)
- **인도네시아·UAE의 2027년 적용 예정 연령 보증 세부 법령 원문**: 정보 미확인 (사유: 1차 출처 미확보; Apple 개발자 공지에서 곧 적용 예정임만 확인)

---

## 5. 출처 목록

### Sources

[1] https://www.inplp.com/publications/brazil-s-eca-digital-is-child-safety-now-a-product-requirement — Brazil's ECA Digital: Is Child Safety Now a Product Requirement? (INPLP) | 발행일: 2026-10-08 | 원문 열람
[2] https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-protection-minors — Commission publishes guidelines on the protection of minors (DSA) | 발행일: 2025-07-14 | 원문 열람
[3] https://www.gov.uk/government/news/keeping-children-safe-online-changes-to-the-online-safety-act-explained — Keeping children safe online: changes to the Online Safety Act explained (GOV.UK) | 발행일: 게시일 미표기 | 원문 열람
[4] https://developer.apple.com/support/age-assurance/ — Age assurance frameworks and updates (Apple Developer Support) | 발행일: 게시일 미표기 | 원문 열람
[5] https://developer.android.com/blog/posts/delivering-safer-age-appropriate-experiences-on-google-play?hl=ko&auto_signin=false — Google Play에서 더 안전하고 연령에 적합한 환경 제공 (Android Developers' Blog) | 발행일: 게시일 미표기 | 원문 열람
[6] https://support.google.com/googleplay/android-developer/answer/9893335 — Google Play Families Policies (Play Console Help) | 발행일: 게시일 미표기 | 원문 열람
[7] https://support.apple.com/en-us/105055 — Approve what your child can purchase and download with Ask to Buy (Apple Support) | 발행일: 2026-09-14 | 원문 열람
[8] https://www.mi.com/au/support/guidance/parental_control/ — How to set up and use parental controls on Xiaomi products (Xiaomi Support) | 발행일: 게시일 미표기 | 원문 열람
[9] https://developer.huawei.com/consumer/en/appgallery/ — AppGallery (HUAWEI Developers) | 발행일: 게시일 미표기 | 원문 열람
[10] https://www.samsung.com/us/support/answer/ANS10002400/ — Manage Family groups and parental controls with your Samsung Account (Samsung US Support) | 발행일: 2026-12-07 | 원문 열람
[11] https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule — Federal Register :: Children's Online Privacy Protection Rule (90 FR 16918) | 발행일: 2025-04-22 | 원문 열람
[12] https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312 — eCFR 16 CFR Part 312 (COPPA Rule) | 발행일: 게시일 미표기 | 원문 열람
[13] https://support.google.com/families/answer/7101025 — Get started with Family Link (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[14] https://support.google.com/families/answer/16109150?hl=en — Guide your child's Gemini Apps experience (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[15] https://support.apple.com/en-us/102617 — Create an Apple Account for your child or teen (Apple Support) | 발행일: 2026-12-14 | 원문 열람
[16] https://consumer.huawei.com/en/privacy/privacy-statement-huawei/ — Privacy Statement (HUAWEI Global) | 발행일: 게시일 미표기 | 원문 열람
[17] https://support.apple.com/en-us/105121 — Set up parental controls to manage your child's iPhone or iPad (Apple Support) | 발행일: 게시일 미표기 | 원문 열람
[18] https://privacy.mi.com/all/en_US/ — Privacy at Xiaomi (Global) | 발행일: 게시일 미표기 | 원문 열람
[19] https://www.apple.com/child-safety/ — Child Safety (Apple) | 발행일: 게시일 미표기 | 원문 열람
[20] https://developer.apple.com/app-store/review/guidelines/ — App Review Guidelines (Apple Developer) | 발행일: 게시일 미표기 | 원문 열람
[21] https://www.samsung.com/sec/apps/samsung-kids/ — Samsung Kids (Samsung 대한민국) | 발행일: 게시일 미표기 | 원문 열람
[22] https://blog.google/innovation-and-ai/technology/families/ask-family-link-parental-controls/ — Ask Family Link: Manage parental controls just by asking (Google Blog) | 발행일: 2026-12-01 | 원문 열람
[23] https://support.apple.com/en-us/109036 — Set up Apple Watch for a family member (Apple Support) | 발행일: 2026-10-27 | 원문 열람
[24] https://www.imda.gov.sg/resources/press-releases-factsheets-and-speeches/press-releases/2025/online-safety-code-of-practice-for-app-distribution-services — New Online Safety Code of Practice for App Distribution Services (IMDA) | 발행일: 2025-01-15 | 원문 일부만 열람
[25] https://www.gov.br/mj/pt-br/assuntos/seus-direitos/classificacao-1 — Classificação Indicativa (MJSP Brazil) | 발행일: 게시일 미표기 | 원문 열람
[26] https://www.grac.or.kr/ — 게임물관리위원회 공식 누리집 | 발행일: 게시일 미표기 | 원문 열람
[27] https://support.google.com/googleplay/answer/6209544 — Apps & Games content ratings on Google Play (Google Play Help) | 발행일: 게시일 미표기 | 원문 열람
[28] https://developer.samsung.com/galaxy-store — Galaxy Store (Samsung Developers) | 발행일: 게시일 미표기 | 원문 열람
[29] https://www.apple.com/us-edu/store — Education Pricing and Student Discounts (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[30] https://www.mi.com/global/hyperos/ — HyperOS 4 (Xiaomi Global) | 발행일: 게시일 미표기 | 원문 열람
[31] https://www.samsung.com/sec/smartthings/app/ — SmartThings 앱 공식 안내 (Samsung 대한민국) | 발행일: 게시일 미표기 | 원문 열람
[32] https://safety.google/settings/parental-controls/ — Google's Parental Controls and Family Link (Safety Center) | 발행일: 게시일 미표기 | 원문 열람
[33] https://trust.mi.com/ — Xiaomi Trust Center | 발행일: 게시일 미표기 | 원문 열람
[34] https://www.huawei.com/en/trust-center — Trust Center (Huawei) | 발행일: 게시일 미표기 | 원문 열람
[35] https://www.gov.br/anpd/pt-br — Agência Nacional de Proteção de Dados (ANPD) | 발행일: 게시일 미표기 | 원문 열람
[36] https://pipc.go.kr/np/ — 개인정보보호위원회 공식 누리집 | 발행일: 게시일 미표기 | 원문 열람
