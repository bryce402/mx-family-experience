# MX Family & Minor Safety 서비스 벤치마크 딥다이브 (S1~S7)

- **조사 기준 시점 (UTC / KST)**: `2026-12-25T01:51:00Z` / `2026-12-25 10:51 KST`
- **대상 제품·조직**: 삼성전자 MX사업부 — Galaxy 스마트폰·태블릿·워치 및 삼성 서비스
- **경쟁사**: Google, Apple, Xiaomi, Huawei (+ 자사 비교 기준 Samsung 공식 공개 문서)
- **관할권 범위**: 주력(`KR, US, EU, UK, LATAM`) + 보조(`SEA, MENA`) + 글로벌(`GLOBAL`) / 제외(`CN` — 본문 인용 완전 금지)
- **작성 규칙**: 설정 경로·단계 수·기본값은 직접 원문을 열람한 공식 공개 지원 문서 기준만 기재하며, 확인 불가 항목은 빈 칸 없이 `정보 미확인 (사유: ...)`으로 표기한다. 해석·평가·스코어카드·갭 도출에는 `[해석]`을 명시한다.

---

## S1. 자녀 계정 체계

### S1.1 기능 분해 매트릭스

| 세부 기능 | Google | Apple | Xiaomi | Huawei | Samsung *(공개)* |
|---|---|---|---|---|---|
| **13세 미만 전용 자녀 계정** | 지원 (Family Link 감독 계정, 국가별 기준 연령 적용) [1] | 지원 (Family Sharing 내 Child Account 필수) [2][3] | Google 계정·Family Link 연동 [4] | 글로벌 개인정보방침 내 미성년자 처리 규정 [5] | 지원 (13세 미만 필수 가족 그룹 가입) [6] |
| **13~17세 청소년(Teen) 관리** | 기존 계정에 감독 추가 가능 [1] | 18세 미만까지 Child/Teen Account 지원(법정 지역은 18세 미만 가족 공유 의무) [2][7] | Google Family Link 연동 [4] | 정보 미확인 (사유: 1차 출처 미확보) | 초대 기반 가족 그룹 가입 가능, 보호자 통제는 자동 미적용(수동 활성화 필요) [6] |
| **가족 그룹 최대 인원·제약** | 관리자 포함 6인(초대 5인), 12개월 내 변경 1회 [8] | 대표자 포함 6인(초대 5인), 연간 최대 2개 그룹, 동일 국가 필수 [9] | 정보 미확인 (사유: 글로벌 문서 없음) | 정보 미확인 (사유: 1차 출처 미확보) | 18세 미만 대표자 불가; 최대 인원은 `정보 미확인 (사유: 1차 출처 미확보)` [6] |
| **2단계 인증(2FA) 전화번호** | 정보 미확인 (사유: 자녀 2FA 번호 위임 원문 미확보) | 대표자·다른 성인 번호 또는 자녀 본인 번호 선택 가능 [2] | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) | 성인/청소년 계정 생성 시 2FA 전화번호 등록; 13세 미만은 이메일 인증코드 [6] |

### S1.2 실제 UX 흐름 (설정 경로·단계 수·기본값)
- **Apple (iPhone/iPad 기준, 약 7단계)** [2]: `Settings > Family > Add Member(+) > Create Child Account > Continue > 이름·생년월일 입력 > 성인 확인 > @icloud.com 또는 기존 이메일 선택 > 암호 설정 > 2FA 번호 선택`.
  - **기본값**: 연령 기반 기본 보호 자동 활성화; 법정 지역(TX·CA 등)은 18세 미만 가족 공유 의무 [2][7].
- **Samsung (Galaxy One UI 기준, 약 10단계)** [6]: 먼저 `Settings > Samsung account > Family > Create family group`으로 가족 그룹 생성 후, `Family > Invite family member > Create child account > Child Privacy Disclosure 동의 > 선택 약관 동의 > 신용카드 보안코드(CVV) 검증(미등록 시 카드 등록) > 자녀 정보 입력 > Create account > 자녀 이메일 인증코드 확인 > 웹·연령등급·다운로드 보호자 통제 설정 > 보호자 PIN 2회 입력 > Done`.
  - **기본값**: 13세 미만은 가족 그룹 가입 및 보호자 통제 필수; 13~17세 청소년은 가족 그룹 가입 시 보호자 통제 **기본 OFF** [6].
- **Google (Family Link 기준)**: Family Link 앱 또는 `familylink.google.com`에서 18세 이상 부모 Google 계정으로 자녀 계정 생성 또는 기존 계정 감독 연결 [1]. 세부 화면별 단계 수는 `정보 미확인 (사유: 세부 생성 화면 문서 미확보)`.
- **Xiaomi / Huawei**: Xiaomi는 Google Family Link 흐름을 호출하며 [4], Huawei 글로벌 자녀 계정 생성 경로는 `정보 미확인 (사유: 1차 출처 미확보)`.

### S1.3 강점 / 약점
- **Apple**: 기기 초기 설정 중 `Age Range(Child/Teen)` 선택 및 `Connect Later` 지원, 보호자 전화번호를 자녀 2FA로 대리 지정할 수 있어 유아·초등생 온보딩 마찰이 낮다 [2]. 단, 동일 국가 제약이 엄격하다 [9].
- **Google**: 보호자가 iOS·Android·웹 어디서나 Family Link로 자녀 계정을 관리할 수 있다 [1]. 단, iOS 자녀 기기는 감독 불가다 [1].
- **Samsung**: One UI 설정 내에서 가족 그룹과 자녀 계정을 바로 생성할 수 있으나 [6], 13~17세 청소년 가입 시 보호자 통제가 기본 OFF이며, 자녀 계정 생성 전 부모 신용카드 등록·CVV 확인과 자녀 이메일 별도 인증코드 입력까지 10단계 이상이 필요하다 [6].

### S1.4 규제 정합성
- 미국 텍사스(2026-06-04)·캘리포니아(2027-01-01) 및 브라질 ECA Digital(16세 이하 보호자 연결)은 13세 미만뿐 아니라 **13~17세 청소년 구간**의 가족 연결과 연령 보증을 요구한다 [7][10]. Apple은 18세 미만까지 Child/Teen Account 체계를 확장해 정합성이 높다 [2][7].

### S1.5 자사 관점 갭 [해석]
- [해석] 삼성은 13세 미만과 13~17세 사이에 **연령대별 자동 보호 기본값 단절**이 존재한다. 청소년 계정 생성·초대 수락 시 관할권 법령에 따라 보호자 통제·연령 등급·연령 보증 공유 기본값이 자동 적용되는 "Teen Safety Tier" 도입이 필요하다.

---

## S2. 보호자 통제

### S2.1 기능 분해 매트릭스

| 세부 기능 | Google | Apple | Xiaomi | Huawei | Samsung *(공개)* |
|---|---|---|---|---|---|
| **화면 시간·스케줄** | 일일 제한(기기별 적용), 요일별 스케줄, 취침·School Time, 보너스 시간 [1][11] | `Time Allowances`(카테고리별 예산+연령 가이드), `Screen Time Schedules`(등교 전/중/후), 즉시 일시정지 [3][12] | Family Link 연동으로 일일/주간 제한·휴식·수업 잠금 [4] | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인) | Samsung Kids 내 일일 놀이시간; 일반 단말은 Family Link 병행 [6][13] |
| **앱 허용·차단·예외 요청** | 앱별 차단/허용(1분 경고 후 5분 내 반영), Play 결제 승인 [1] | `Ask to Buy`, 앱 차단(홈 화면 흐림), iOS 26+ `app exception request` [12][14] | Family Link 앱 사용 제한 연동 [4] | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인) | One UI 9.0+ `Allowed apps`(8.5 이하 `Allowed Samsung apps`), 회색 앱 `Ask in message` / `Ask in person` [6] |
| **웹·커뮤니케이션·AI 통제** | SafeSearch·Play 등급, Gemini 13세 미만 부모 옵트인+필터, `Ask Family Link` AI 도우미 [11][15] | `Ask to Browse`(Safari 등), `Limit Adult Websites`, `Allowed Contacts`, `Communication Safety`(노출·잔혹·폭력), Siri/Apple Intelligence 항목별 차단 [12] | Family Link 연동 [4] | 정보 미확인 (사유: 1차 출처 미확보) | 웹 콘텐츠 필터, 앱·게임 연령 등급, 다운로드·구매 제한; Galaxy AI 미성년자 통제는 `정보 미확인 (사유: 1차 출처 미확보)` [6] |
| **시력·건강 보호** | 정보 미확인 (사유: 1차 출처 미확보) | `Screen Distance`(근시 예방, 아동 계정 기본 ON) [12] | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) |

### S2.2 실제 UX 흐름 (설정 경로·단계 수·기본값)
- **Apple (iOS 27 기준, 약 4~5단계)** [12]:
  - 앱·웹 승인: `Settings > Family > [자녀 이름] > Apps & Websites > Restrictions > Ask to Buy / Filtering(Approved Websites Only 또는 Limit Adult Websites)`.
  - AI 통제: `Settings > Family > [자녀 이름] > Content & Privacy Restrictions > Siri > Writing Assistance / Image Creation > Allowed 또는 Blocked`.
  - **기본값**: 13세 미만 `Ask to Buy`·`Ask to Browse`·`Screen Distance` 기본 ON; 18세 미만 `Limit Adult Websites` 기본 ON [12].
- **Google (Family Link 기준, 약 4~6단계 또는 대화형 1단계)** [1][11][15]:
  - 화면 시간: `Family Link 앱 > 좌상단 자녀 선택 > Screen time > Time limits > Daily limit ON > Weekly schedule`.
  - Gemini 통제: `Family Link 앱 > 자녀 선택 > Controls > Gemini > Gemini Apps > ON/OFF`.
  - 대화형(US 영어): `Ask Family Link` 채팅창에 "Adjust downtime to 8 p.m." 입력 1단계로 즉시 적용 [11].
  - **기본값**: Play Age Signals 공유 기본 OFF [16]; Gemini 앱 13세 미만 기본 OFF(부모 옵트인) [15].
- **Samsung (Galaxy One UI 기준, 약 4~5단계)** [6]:
  - 허용 앱: `Settings > [Samsung account] > Family > [자녀 프로필] > Allowed apps (One UI 9.0+) 또는 Allowed Samsung apps (One UI 8.5 이하) > 토글`.
  - 청소년 통제 활성화(청소년 기기 직접 조작, 약 7단계): `Settings > [청소년 Samsung account] > Family > [청소년 프로필] > 더보기(⋮) > Turn on parental controls > 부모 비밀번호 입력 > 설정 및 PIN 입력`.
  - **기본값**: 13세 미만 기본 ON, 13~17세 기본 OFF [6].
- **Xiaomi (약 5단계)** [4]: `Settings > Digital Health and Parental Controls > Parental control > Google Family Link 연동`.

### S2.3 강점 / 약점
- **Apple**: `Ask to Browse`, `Allowed Contacts`, `Communication Safety`, `Screen Distance`, `Siri/AI` 통제가 단일 `Family > [자녀]` 허브에 통합되어 기본값 강도와 완성도가 가장 높다 [12].
- **Google**: `Ask Family Link` 자연어 제어와 크로스 플랫폼(iOS 보호자 앱 + 웹) 접근성이 탁월하다 [1][11]. 단, 일일 시간 제한이 기기별로 중복 부여(2시간 설정 시 폰·태블릿 각 2시간)되는 한계가 있다 [1].
- **Samsung**: One UI 9.0에서 `Allowed apps`로 비삼성 앱까지 제어 범위를 확장한 것은 큰 진전이나 [6], 비삼성 폰 보호자의 원격 승인 수단이 없어 대면(`Ask in person`)만 가능하고 [6], 스크린타임·통신 안전·AI 통제가 Samsung Account 단일 화면에 완결되어 있지 않다.

### S2.4 규제 정합성
- EU DSA 가이드라인(과도한 사용 유도 비활성화·AI 안전장치·연락 차단)과 UK OSA(낯선 성인 DM 차단)에 대해 Apple(`Allowed Contacts`, `Communication Safety`, `Siri` 통제)과 Google(`Gemini` 필터, `School Time`)이 높은 정합성을 보인다 [12][15][17][18].

### S2.5 자사 관점 갭 [해석]
- [해석] ① **비삼성 보호자용 원격 승인(웹/크로스 플랫폼 앱)** 부재 ② **Galaxy AI 기능별 미성년자 허용·차단 토글** 부재 ③ **Google Family Link와 Samsung Parental Controls의 이중 설정 피로도** 해소가 핵심 갭이다.

---

## S3. 가족 요금제·구독 공유 및 가족간 정보 공유

### S3.1 기능 분해 매트릭스 (요금제·구독 공유)

| 세부 기능 | Google | Apple | Xiaomi | Huawei | Samsung *(공개)* |
|---|---|---|---|---|---|
| **통합 가족 구독 번들** | Google One (100GB / AI Plus 2TB / AI Pro 5TB, 최대 5인 공유) [19] | Apple One (Family $27.95/월, Premier $39.95/월, 최대 5인 공유) [20] | 정보 미확인 (사유: 글로벌 문서 없음) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 해당 지역 문서 없음) |
| **앱·콘텐츠 구매 공유** | Google 가족 그룹 기반 Play·YouTube 구독 공유 [8] | `Purchase Sharing`으로 앱·미디어·도서 공유(개별 항목 숨기기 가능) [9] | 정보 미확인 (사유: 글로벌 문서 없음) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) |
| **가족 금융·용돈 기능** | Google Wallet for kids (도움말 목차 확인, 세부 사양 원문 미열람 → 정보 미확인 (사유: 1차 출처 미확보)) [15] | `Apple Cash Family`(Messages 용돈·거래 대상 제한, 미국 한정) + `Apple Card Family`(13세 이상 참여자, 미국 한정) [9] | 정보 미확인 (사유: 글로벌 문서 없음) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) |

### S3.1-B 가족간 정보 공유 서비스 *(별도 하위 절 — 가족 전용 / 가족 외에도 사용 가능 라벨)*

| 회사 | 서비스·기능명 | 분류 라벨 | 공유 대상 정보 및 특징 (1차 출처 확인) |
|---|---|---|---|
| **Apple** | Family Sharing 구매·구독·iCloud+ 공유 | `가족 전용` | 최대 5인과 구독·스토리지 공유, 개인 파일·사진·추천 이력은 철저히 분리 [9][20] |
| **Apple** | Find My 위치 공유 및 도착/이탈 맞춤 알림 | `가족 외에도 사용 가능` | 가족 기기 오프라인 위치·Precision Finding 및 학교/집 도착·이탈 자동 알림 [9] |
| **Apple** | Apple Cash Family / Apple Card Family | `가족 전용` | 자녀 잔액·최근 거래 열람, 송금 대상 제한, 가족 공동 신용카드 지출 한도(미국 한정) [9] |
| **Apple** | Health Sharing (Time in Daylight 등) | `가족 외에도 사용 가능` | 부모가 Health 앱에서 자녀 Apple Watch의 일광 노출 시간 등 건강 지표 확인 [21] |
| **Google** | Family Link 위치 공유 | `가족 전용` | 부모가 Family Link 앱에서 자녀 Android·호환 Fitbit 기기 위치 확인 [1] |
| **Google** | Google One 스토리지 공유 (Photos·Drive·Gmail) | `가족 전용` | 최대 5인과 총 클라우드 용량 공유(개인 파일은 분리) [19] |
| **Google** | Google 가족 그룹 기본 프로필 공유 | `가족 전용` | 가족 구성원 간 이름·사진·이메일 확인 및 YouTube TV 등 구독 공유 [8] |
| **Samsung** | Shared family album (공유 가족 앨범) | `가족 전용` | Samsung Account 가족 그룹 구성원이 가족 사진·추억을 함께 보관·공유 [6] |
| **Samsung** | SmartThings 장소·기기·자동화 루틴 QR 공유 | `가족 외에도 사용 가능` | QR 코드로 가족이나 친구에게 스마트홈 장소·3D 맵 뷰·자동화 루틴 공유(Android/iOS 지원) [22] |
| **Xiaomi / Huawei** | 글로벌 가족간 정보 공유 전용 서비스 | `정보 미확인 (사유: 1차 출처 미확보)` | Xiaomi는 Family Link 위치 공유 연동만 확인 [4]; Huawei 글로벌 가족 정보 공유 원문 미확보 |

### S3.2 실제 UX 흐름 (설정 경로·단계 수·기본값)
- **Apple Family Sharing & Apple One** [9][20]: `Settings > [내 이름] > Family > +(Invite Others)` (3단계) 또는 `Settings > Account > Manage Subscriptions`에서 Apple One 가입. **기본값**: Family Sharing은 자동 활성화되지 않으며 대표자가 직접 설정; iCloud+ 공유 시 개인 사진·파일은 기본 비공개 [9][20].
- **Google 가족 그룹** [8]: `프로필 > Settings > Family sharing > Manage > Create a family group > Confirm > 이메일/전화번호 초대` (6단계). **기본값**: 개인 시청 기록·라이브러리 비공유 [8].
- **Samsung 공유 가족 앨범·SmartThings** [6][22]: 가족 그룹 생성(`Settings > Samsung account > Family > Create family group`) 후 공유 가족 앨범 이용; SmartThings는 앱 내 QR 코드 생성으로 장소·루틴 공유(세부 탭 단계 수는 `정보 미확인 (사유: 1차 출처 미확보)`).

### S3.3 강점 / 약점
- **Apple**: 구독(`Apple One`) + 위치(`Find My`) + 건강(`Health Sharing`) + 금융(`Apple Cash/Card Family`) 4개 축이 가족 그룹에 결속되어 이탈 비용(switching cost)이 극대화된다 [9][20][21].
- **Google**: 클라우드와 생성형 AI 한도(`Google AI Plus/Pro`)를 가족 스토리지와 묶어 최신 AI 수요를 가족 그룹 락인으로 전환한다 [19].
- **Samsung**: 모바일+가전(`SmartThings` 3D 맵·루틴 QR 공유 + `공유 가족 앨범`)이라는 독보적 가전 연계 자산을 보유했으나 [6][22], 구독·결제·건강·위치 정보가 하나의 "삼성 가족 허브"로 통합되어 있지 않다.

### S3.4 규제 정합성
- Apple·Google 모두 가족 구독 공유 시에도 구성원 개별 계정과 개인 프라이버시(사진·시청 이력 분리)를 유지해 미성년자 데이터 분리 원칙에 부합한다 [8][9]. Google One AI 요금제는 18세 이상 연령 제한 적용 가능성을 명시한다 [19].

### S3.5 자사 관점 갭 [해석]
- [해석] 삼성의 가족간 정보 공유는 **갤러리(공유 가족 앨범) + SmartThings(홈/위치/루틴)**가 각 앱에 흩어져 있다. 이를 `Samsung Account > Family` 허브 아래 "가족 위치(SmartThings Find)·가족 홈(SmartThings)·가족 앨범·가족 헬스(Samsung Health)·가족 용돈(Samsung Wallet)"의 통합 카드로 엮고, 가족 전용/일반 공유 경계를 명확히 설계해야 갤럭시 락인 효과가 완성된다.

---

## S4. 키즈 콘텐츠·키즈 모드

### S4.1 기능 분해 매트릭스

| 세부 기능 | Google | Apple | Xiaomi | Huawei | Samsung *(공개)* |
|---|---|---|---|---|---|
| **OS 내장 키즈 샌드박스 모드** | Google Kids Space (공식 세부 지원 문서 미수집 → 정보 미확인 (사유: 1차 출처 미확보)) | 별도 키즈 런처 대신 Setup Assistant 필수 앱 선별 + Screen Time 단일 체계 [3] | 정보 미확인 (사유: 글로벌 문서 없음) | Kids Corner (글로벌 공식 원문 도달 실패 → 정보 미확인 (사유: 소스 도달 실패)) | **Samsung Kids** (Android 9.0+ 빠른 설정 창 원터치, 별도 앱 설치 불필요) [13] |
| **큐레이션 키즈 앱/콘텐츠** | Play `Teacher Approved` 프로그램 + YouTube Kids [23] | App Store `Kids` 섹션(11세 이하, 강화된 프라이버시·안전 심사) + Apple Arcade(광고·인앱결제 없는 200+ 게임) [3][20] | 정보 미확인 (사유: 글로벌 문서 없음) | 정보 미확인 (사유: 1차 출처 미확보) | 자체 캐릭터(크로크로·쿠키·리사·바비·레오·핀) 기반 미술·음악·코딩 학습 앱 및 콘텐츠 페이지 [13] |

### S4.2 실제 UX 흐름 (설정 경로·단계 수·기본값)
- **Samsung Kids (약 3~4단계)** [13]: `화면 아래로 드래그(빠른 설정 창) > Samsung Kids 버튼 터치 > 첫 화면 [계속] > PIN 입력(단말 잠금 설정 시 기존 잠금 해제 방식 그대로 사용 가능)`. 아이보호 설정은 `Samsung Kids 메인 > 더 보기 > 아이보호`에서 놀이시간·허용 앱·연락처 지정.
- **Apple Setup Assistant 기반 시작** [3]: 자녀 기기 초기 설정 중 `Setup Assistant`에서 필수 앱·권장 세트·특정 앱만 선택해 시작하고 성장에 따라 점진 추가.
- **Google / Xiaomi / Huawei**: 세부 설정 단계는 `정보 미확인 (사유: 1차 출처 미확보)`.

### S4.3 강점 / 약점
- **Samsung**: 부모 폰을 유아에게 잠시 건네줄 때 빠른 설정 창 원터치로 즉시 안전한 캐릭터 놀이터에 진입하는 **단말 공유(Shared Device) UX**는 Apple·Xiaomi 대비 확실한 강점이다 [13]. 단, 초등 고학년 이상 자녀의 개인 기기 단계로 자연스럽게 이어지는 성장 전환(Graduation) UX 연결은 공개 문서상 확인되지 않는다.
- **Apple**: 별도 키즈 모드 대신 `Apple Arcade`(무광고·무인앱결제 200+ 게임)와 App Store Kids(11세 이하)로 유료·안심 콘텐츠 생태계를 구축했다 [3][20].

### S4.4 규제 정합성
- Google Play `Teacher Approved`·Families 정책과 Apple App Store Kids·Apple Arcade(광고·인앱결제 제거)는 브라질 ECA Digital(루트박스·상업적 착취 금지) 및 EU DSA(상업적 문해력 보호)와 정합성이 높다 [10][17][20][23].

### S4.5 자사 관점 갭 [해석]
- [해석] `Samsung Kids`의 강력한 유아 진입 UX를 **성장 단계별 모드 전환(유아 Samsung Kids → 초등 저학년 제한 런처 → 청소년 자율 보호 모드)**으로 연속 설계하고, Galaxy Store 내 "무광고·교사/전문가 검증 키즈 앱" 큐레이션 배지를 결합하면 유아기 유입 고객의 이탈을 막을 수 있다.

---

## S5. 기기·웨어러블

### S5.1 기능 분해 매트릭스

| 세부 기능 | Google | Apple | Xiaomi | Huawei | Samsung *(공개)* |
|---|---|---|---|---|---|
| **자녀 폰 없는 독립 키즈 워치 설정** | 호환 Fitbit 기기 Family Link 감독·위치 지원 [1] | **Apple Watch For Your Kids** (Series 4/SE+ 셀룰러, 부모 iPhone으로 설정, Schooltime·Find My·일광시간) [21] | 정보 미확인 (사유: 글로벌 키즈 워치 지원 문서 미확보) | 정보 미확인 (사유: 글로벌 키즈 워치 지원 문서 미확보) | Galaxy Watch 단독 키즈 모드 공식 지원 문서 미수집 → 정보 미확인 (사유: 1차 출처 미확보) |
| **한국(KR) 지원 여부** | 정보 미확인 (사유: 1차 출처 미확보) | **한국 미지원 명시** (*"not available in Italy, Korea..."*) [21] | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) | SmartThings·Samsung Kids 한국 공식 지원 [13][22] |
| **연령별 헬스·결제 제한** | 정보 미확인 (사유: 1차 출처 미확보) | 13세 미만 활동 분 목표·고/저심박 13+·HRV/낙상감지 18+·ECG/혈중산소 등 미지원·Apple Cash Family(US <18) [21] | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) |

### S5.2 실제 UX 흐름 (설정 경로·단계 수·기본값)
- **Apple Watch For Your Kids (약 9단계)** [21]: `워치 전원 켜기 > 부모 iPhone 근처 배치 > Set Up for a Family Member > 카메라 페어링 > 암호 설정 > 가족 구성원 선택(자녀 Apple Account 로그인) > Ask to Buy 켜기 > 셀룰러·Wi-Fi 설정 > 위치·Siri·Apple Cash Family 등 기능 선택 > iCloud 공유 연락처 및 Schooltime·Screen Time 암호 설정`.
  - **기본값/제약**: 부모 iPhone과 Family Sharing 그룹 필수; 심전도·수면·혈중산소·국제 로밍 등 성인 기능 기본 비활성 [21].
- **Google / Xiaomi / Huawei / Samsung**: 웨어러블 키즈 온보딩 세부 단계는 `정보 미확인 (사유: 1차 출처 미확보)`.

### S5.3 강점 / 약점
- **Apple**: 스마트폰을 사주기 이른 초등학생을 워치로 먼저 생태계에 편입시키는 `Apple Watch For Your Kids` 완성도가 매우 높으나, **한국·이탈리아 등 핵심 시장 미지원**이 명확한 약점이다 [21].

### S5.4 규제 정합성
- Apple Watch For Your Kids는 13세 미만에게 칼로리 소모 대신 "활동 분(move minutes)"을 적용하고(섭식장애 위험 완화), 18세 미만에서 의료성 지표(ECG·HRV 등)를 차단하는 등 아동 발달·안전 규제와 정합성이 높다 [21].

### S5.5 자사 관점 갭 [해석]
- [해석] Apple이 한국에서 `Apple Watch For Your Kids`를 지원하지 않는 공백은 삼성 MX사업부의 **Galaxy Watch(LTE) 독립 키즈 경험 + Galaxy Tab(Samsung Kids) + SmartTag2** 3각 하드웨어 락인을 구축할 절호의 기회다. 특히 한국 통신 3사와 연계한 "부모 갤럭시 폰으로 원스톱 개통·Schooltime·위치·교통/용돈" UX를 표준화할 가치가 크다.

---

## S6. 보호자 동의·온보딩 플로우

### S6.1 기능 분해 매트릭스

| 세부 기능 | Google | Apple | Xiaomi | Huawei | Samsung *(공개)* |
|---|---|---|---|---|---|
| **초기 기기 셋업 통합 온보딩** | Android 초기 설정 시 Family Link 계정 로그인 지원 [1] | `Setup Assistant`에서 `Child/Teen` 선택 + 필수 앱 선별 + `Connect Later` 지원 [2][3] | 단말 설정 내 `Digital Health`에서 Google 계정 기반 12단계 연동 [4] | 정보 미확인 (사유: 1차 출처 미확보) | 가족 그룹 선행 생성 → 자녀 계정 생성(신용카드 CVV + 이메일 코드 + PIN) [6] |
| **성인/보호자 본인확인 수단** | 18세 이상 부모 Google 계정 [1] | 성인 확인(신용카드 또는 정부 신분증 등, 지역별 상이) [2][7] | 부모 Google 계정 로그인·비밀번호 [4] | 정보 미확인 (사유: 1차 출처 미확보) | 부모 Samsung Account + **신용카드 보안코드(CVV)** 검증 [6] |
| **앱 중대 변경 재동의·동의 철회** | Family Link에서 앱·Gemini 언제든 OFF [1][15] | `PermissionKit(Significant Change API)` 재동의 + 철회 시 앱 실행 차단·`RESCIND_CONSENT` [7] | `About Supervision`에서 감독 중단 [4] | 정보 미확인 (사유: 1차 출처 미확보) | 허용 앱 토글 해제 시 자녀 기기에서 숨김 [6] |

### S6.2 실제 UX 흐름 (설정 경로·단계 수·기본값)
- **Apple 자녀 기기 직접 온보딩 (약 7단계)** [2]: `초기 설정 Age Range 화면(Child/Teen 선택) > Connect Now(또는 Connect Later) > 부모 기기에서 계정 생성 > 생년월일·성인 확인 > 이메일·암호 > 2FA 번호 > 자녀 기기 완료`.
- **Xiaomi 자녀 기기 온보딩 (약 11단계)** [4]: `Settings > Digital Health and Parental Controls > Parental control > Let's do it > 자녀/청소년 계정 선택 > 자녀 로그인 > Next > 부모 Google 계정·암호 입력 > 자녀 암호로 통제 확인 > Google 설정 확인 > 완료`.
- **Samsung 13세 미만 온보딩 (약 10단계)** [6]: `가족 그룹 생성 > Create child account > 약관 2회 동의 > 신용카드 CVV 검증 > 자녀 정보 > 자녀 이메일 인증코드 > 보호자 통제 설정 > 보호자 PIN 2회 > 완료`.

### S6.3 강점 / 약점
- **Apple**: 자녀 기기를 먼저 켜고 `Connect Later`로 일단 기본 보호 상태로 시작한 뒤 나중에 가족 그룹에 연결할 수 있는 유연한 온보딩이 강점이다 [2].
- **Samsung**: 신용카드 CVV 확인은 COPPA 준수 수단으로 명확하지만 [6], 신용카드가 없거나 등록을 꺼리는 보호자에게는 온보딩 이탈 요인이 되며, 자녀용 별도 이메일 계정을 미리 준비해 인증코드를 받아야 하는 번거로움이 있다 [6].

### S6.4 규제 정합성
- 브라질 ANPD 예비 가이드(포용성·비차별 요건: 공식 신분증이나 단일 수단이 없는 이용자 배제 금지 및 대안 수단 제공) 관점에서 단일 신용카드 검증만 제공하면 규제 리스크가 있다 [10].

### S6.5 자사 관점 갭 [해석]
- [해석] ① **초기 셋업(OOBE) 중 `자녀용 기기` 원스톱 분기 + `나중에 가족 연결` 옵션** ② **신용카드 외 지역별 대체 성인 확인 수단**(한국 본인인증, 브라질/EU 신원지갑 등) ③ **중대 변경 재동의 및 동의 철회 표준 이벤트** 구축이 필요하다.

---

## S7. 사후 관리 (활동 리포트·데이터 열람·삭제·이관)

### S7.1 기능 분해 매트릭스

| 세부 기능 | Google | Apple | Xiaomi | Huawei | Samsung *(공개)* |
|---|---|---|---|---|---|
| **활동 리포트 조회** | Family Link 앱에서 앱별 사용 시간 확인 + `Ask Family Link` 패턴 요약 [1][11] | Screen Time에서 기기·앱 사용 현황 확인 및 시간 예산 대비 모니터링 [3][12] | Digital Health에서 화면 사용 통계·앱별 이용 시간 확인 [4] | 정보 미확인 (사유: 소스 도달 실패) | Samsung Kids 내 사용 활동 내역 확인 [13] |
| **자녀 계정 삭제·탈퇴 경로** | Family Link에서 관리(세부 삭제 단계 원문 미확보 → 정보 미확인 (사유: 1차 출처 미확보)) | `account.apple.com` 생년월일 수정·비밀번호 부모 리셋 지원 [2][3] | `Account Settings > About Supervision > Stop supervision` [4] | `Privacy Questions` 페이지를 통한 권리 행사 [5] | **웹 브라우저(`account.samsung.com`)에서 자녀 계정 직접 로그인 → Profile → Manage Samsung account → Delete account** [6] |
| **연령 도래 시 성인 전환·이관** | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) |

### S7.2 실제 UX 흐름 (설정 경로·단계 수·기본값)
- **Samsung 가족 구성원/자녀 삭제** [6]:
  - 성인 제거 (기기 내 4단계): `Settings > Samsung account > Family > 구성원 > Profile info > Remove family member > Remove`.
  - 자녀 계정 삭제 (웹 전환 5단계): `웹 브라우저 account.samsung.com > 자녀 계정 자격증명으로 로그인 > Profile 탭 > Manage Samsung account > Delete account`.
- **Google Ask Family Link 사후 데이터 관리** [11]: 부모가 `Ask Family Link` 채팅 기록을 언제든 열람·삭제 가능하며, 자녀 화면 시간·설정은 AI 학습 미사용이 기본값이다.
- **Apple 비밀번호 복구** [2]: 가족 대표자 또는 보호자가 본인 iPhone에서 자녀 Apple Account 비밀번호를 직접 재설정할 수 있다.

### S7.3 강점 / 약점
- **Google**: `Ask Family Link`를 통해 사후 활동 리포트를 "숫자 나열"이 아니라 "대화형 인사이트 + 개선 제안"으로 진화시켰다 [11].
- **Samsung**: 성인 구성원 제거는 기기 설정에서 4단계로 끝나지만, 자녀 계정 삭제는 웹 브라우저로 이동해 자녀 계정으로 직접 로그인해야 하므로 사후 관리 UX 일관성이 떨어진다 [6].

### S7.4 규제 정합성
- 미국 COPPA 개정(2025) 및 한국 PIPC("개인정보 권리행사는 더 쉽게") 기조에서는 부모가 자녀 데이터를 **열람·수정·삭제·동의 철회**하는 경로가 마찰 없이 명확해야 한다 [24][25].

### S7.5 자사 관점 갭 [해석]
- [해석] 자녀 계정 삭제·데이터 내보내기·비밀번호 리셋·성년 도래 시 자동 전환(Graduation)을 모두 부모 기기의 `Settings > Samsung account > Family` 내에서 완결할 수 있도록 웹 강제 이탈 구간을 제거해야 한다.

---

## 8. 종합 스코어카드 [해석]

> **루브릭 (각 항목 1~5점, 5점 만점 — 공개 1차 출처로 확인된 사양 기반 `[해석]` 평가; 미확인 영역이 많은 Xiaomi·Huawei는 확인 가능 범위 기준 보수적 채점)**

| 평가 차원 | Apple | Google | Samsung *(공개)* | Xiaomi | Huawei |
|---|---|---|---|---|---|
| **기능 완성도** | 5.0 | 4.5 | 3.0 | 2.5 *(Google 의존)* | 정보 미확인 (사유: 원문 도달 실패) |
| **기본값 강도** | 5.0 | 4.0 | 3.0 | 2.5 | 정보 미확인 (사유: 원문 도달 실패) |
| **보호자 편의** | 4.5 | 5.0 | 2.5 | 3.0 | 정보 미확인 (사유: 원문 도달 실패) |
| **규제 선제성** | 5.0 | 4.5 | 2.5 | 2.0 | 정보 미확인 (사유: 원문 도달 실패) |
| **생태계 락인** | 5.0 | 4.0 | 3.5 | 2.0 | 정보 미확인 (사유: 원문 도달 실패) |
| **종합 평균** | **4.9** | **4.4** | **2.9** | **2.4** | **정보 미확인 (사유: 커버리지 공백)** |

---

## 9. 자사가 채워야 할 항목 체크리스트 [해석]

### P0 — 규제 대응 필수 (2027년 상반기 최우선)
- [ ] **OS·Galaxy Store 연령 보증 신호 체계 정립**: US(CA 2027-01-01·TX)·BR(ECA Digital 제12조)·SG(IMDA)·EU(DSA) 대응을 위한 프라이버시 보호형 연령 범주 신호 및 Google Play Age Signals와의 역할 분담 확정 [7][10][16]
- [ ] **13~17세 청소년(Teen) 기본 보호 자동화**: 가족 그룹 가입·청소년 계정 생성 시 관할권별 법정 보호 기본값 자동 적용 (현재 기본 OFF 공백 해소) [6]
- [ ] **보호자 동의 철회 및 중대 변경 재동의 플로우**: 앱 권한 철회 시 즉시 차단 및 개발자 알림 규격 설계 [7]
- [ ] **Galaxy AI 미성년자 보호 정책·토글 공개**: 연령대별 생성형 AI 기능(글쓰기·이미지 생성·대화형 AI) 부모 옵트인/차단 및 데이터 미학습 정책 명문화 [12][15]

### P1 — 보호자 UX 및 가족 락인 강화
- [ ] **비삼성 폰 보호자용 원격 승인 채널**: 웹 포털 또는 크로스 플랫폼 승인 플로우 제공(현재 대면 `Ask in person` 한정 해소) [6]
- [ ] **단일 "삼성 가족 허브" 통합**: `Samsung Account Family` 아래 공유 가족 앨범 + SmartThings(홈/위치/루틴) + Samsung Kids + Galaxy Watch + 가족 용돈/혜택 통합 [6][13][22]
- [ ] **한국 시장 Galaxy Watch 독립 키즈 경험 선점**: Apple Watch For Your Kids 한국 미지원 공백을 겨냥한 원스톱 개통·Schooltime·위치·안전 UX 패키지화 [21]
- [ ] **자녀 계정 온보딩·사후 관리 마찰 제거**: 신용카드 외 지역별 성인 인증 대안 추가, OOBE `자녀용 기기` 분기, 부모 기기 내 자녀 계정 삭제·데이터 관리 완결 [6][10]

---

## 10. 정보 미확인 항목

- **Huawei 글로벌 Digital Balance·Kids Corner·AppGallery 연령 기준·키즈 워치 세부 UX**: 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인)
- **Xiaomi 글로벌 자체 키즈 워치·가족 공유·GetApps 심사 기준**: 정보 미확인 (사유: 해당 지역 문서 없음)
- **Samsung Galaxy Watch 독립 키즈 설정 공식 가이드·Galaxy AI 미성년자 제한 사양·가족 그룹 최대 인원**: 정보 미확인 (사유: 1차 출처 미확보)
- **전 사(5사) 자녀 계정 성년(18세/14세) 도래 시 자동 졸업·데이터 이관 UX 상세**: 정보 미확인 (사유: 1차 출처 미확보)

---

## 11. 출처 목록

### Sources

[1] https://support.google.com/families/answer/7101025 — Get started with Family Link (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[2] https://support.apple.com/en-us/102617 — Create an Apple Account for your child or teen (Apple Support) | 발행일: 2026-12-14 | 원문 열람
[3] https://www.apple.com/child-safety/ — Child Safety (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[4] https://www.mi.com/au/support/guidance/parental_control/ — How to set up and use parental controls on Xiaomi products (Xiaomi Support) | 발행일: 게시일 미표기 | 원문 열람
[5] https://consumer.huawei.com/en/privacy/privacy-statement-huawei/ — Privacy Statement (HUAWEI Global) | 발행일: 게시일 미표기 | 원문 열람
[6] https://www.samsung.com/us/support/answer/ANS10002400/ — Manage Family groups and parental controls with your Samsung Account (Samsung US Support) | 발행일: 2026-12-07 | 원문 열람
[7] https://developer.apple.com/support/age-assurance/ — Age assurance frameworks and updates (Apple Developer Support) | 발행일: 게시일 미표기 | 원문 열람
[8] https://support.google.com/families/answer/7251139 — Create & manage a shared YouTube TV membership, or family group (Google Help) | 발행일: 게시일 미표기 | 원문 열람
[9] https://www.apple.com/family-sharing/ — Family Sharing (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[10] https://www.inplp.com/publications/brazil-s-eca-digital-is-child-safety-now-a-product-requirement — Brazil's ECA Digital: Is Child Safety Now a Product Requirement? (INPLP) | 발행일: 2026-10-08 | 원문 열람
[11] https://blog.google/innovation-and-ai/technology/families/ask-family-link-parental-controls/ — Ask Family Link: Manage parental controls just by asking (Google Blog) | 발행일: 2026-12-01 | 원문 열람
[12] https://support.apple.com/en-us/105121 — Set up parental controls to manage your child's iPhone or iPad (Apple Support) | 발행일: 게시일 미표기 | 원문 열람
[13] https://www.samsung.com/sec/apps/samsung-kids/ — Samsung Kids (Samsung 대한민국) | 발행일: 게시일 미표기 | 원문 열람
[14] https://support.apple.com/en-us/105055 — Approve what your child can purchase and download with Ask to Buy (Apple Support) | 발행일: 2026-09-14 | 원문 열람
[15] https://support.google.com/families/answer/16109150?hl=en — Guide your child's Gemini Apps experience (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[16] https://developer.android.com/blog/posts/delivering-safer-age-appropriate-experiences-on-google-play?hl=ko&auto_signin=false — Google Play에서 더 안전하고 연령에 적합한 환경 제공 (Android Developers' Blog) | 발행일: 게시일 미표기 | 원문 열람
[17] https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-protection-minors — Commission publishes guidelines on the protection of minors (DSA) | 발행일: 2025-07-14 | 원문 열람
[18] https://www.gov.uk/government/news/keeping-children-safe-online-changes-to-the-online-safety-act-explained — Keeping children safe online: changes to the Online Safety Act explained (GOV.UK) | 발행일: 게시일 미표기 | 원문 열람
[19] https://one.google.com/about/plans — Plans & Pricing (Google One) | 발행일: 게시일 미표기 | 원문 일부만 열람
[20] https://www.apple.com/apple-one/ — Apple One (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[21] https://support.apple.com/en-us/109036 — Set up Apple Watch for a family member (Apple Support) | 발행일: 2026-10-27 | 원문 열람
[22] https://www.samsung.com/sec/smartthings/app/ — SmartThings 앱 공식 안내 (Samsung 대한민국) | 발행일: 게시일 미표기 | 원문 열람
[23] https://support.google.com/googleplay/android-developer/answer/9893335 — Google Play Families Policies (Play Console Help) | 발행일: 게시일 미표기 | 원문 열람
[24] https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule — Federal Register :: Children's Online Privacy Protection Rule (90 FR 16918) | 발행일: 2025-04-22 | 원문 열람
[25] https://pipc.go.kr/np/ — 개인정보보호위원회 공식 누리집 | 발행일: 게시일 미표기 | 원문 열람
