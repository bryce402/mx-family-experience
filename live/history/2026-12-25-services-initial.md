# MX Family & Minor Safety 조사 — 서비스 (Services)

- **조사 기준 시점 (UTC / KST)**: `2026-12-25T01:51:00Z` / `2026-12-25 10:51 KST`
- **대상 조직 / 독자**: 삼성전자 MX사업부 서비스 경험기획 (아동·미성년자·가족 경험 담당)
- **의사결정 대상**: 갤럭시 및 삼성 서비스의 보호 플로우 설계 및 가족 사용자 락인 경험 기획
- **감시 대상**: Google, Apple, Xiaomi, Huawei (+ 자사 비교 기준 Samsung 공개 문서)
- **관할권 범위**: 주력(`KR, US, EU, UK, LATAM`) / 보조(`SEA, MENA`) / 글로벌(`GLOBAL`) / 제외(`CN` — 본문 인용 완전 금지)
- **작성 규칙**: 본 문서는 자기완결 보고서로 출처 번호를 `[1]`부터 독립 부여한다. 원문 열람 1차 출처만 인용하며 해석은 `[해석]`으로 분리하고 확인 불가 항목은 `정보 미확인 (사유: ...)`으로 표기한다.

---

## 1. 자녀 계정 체계 및 가족 그룹 구조

| 항목 | Google | Apple | Xiaomi | Huawei | Samsung *(공개 문서 기준)* |
|---|---|---|---|---|---|
| **자녀 계정 연령 기준** | 13세 미만(국가별 상이) 감독 계정 생성 및 기존 계정 감독 추가 [1] | 13세 미만 필수·최대 18세(법정 지역은 18세 미만 가족 공유 의무) [2][3] | Google 계정·Family Link 연동 [4] | 글로벌 개인정보방침 내 미성년자 처리 규정 [5] | 13세 미만 필수 가족 가입·13~17세 초대 기반 선택 가입 [6] |
| **가족 그룹 최대 인원** | 관리자 1인 + 최대 5인(총 6인), 12개월 내 가족 변경 1회 제한 [7] | 대표자 1인 + 최대 5인(총 6인), 연간 최대 2개 그룹 가입 가능 [8] | 정보 미확인 (사유: 글로벌 자체 가족 그룹 문서 없음) | 정보 미확인 (사유: 글로벌 가족 그룹 지원 문서 미확보) | 가족 그룹 지원(18세 미만은 대표자 불가, 최대 인원 공개 문서 미명시 → 정보 미확인 (사유: 1차 출처 미확보)) [6] |
| **동일 국가·가구 요건** | 부모와 자녀 동일 국가 거주 필수(YouTube TV 등은 동일 가구 요건) [1][7] | 모든 가족 구성원 동일 국가(home country) 필수 [8] | Google Family Link 요건 준용 [4] | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) |
| **보호자 기기 제약** | Android 6.0+, iOS 16+, Chromebook 또는 웹(`familylink.google.com`) [1] | 주로 Apple 기기(iPhone/iPad/Mac) 관리; 보호자 비Apple 기기 시 자녀 기기에서 직접 설정 가능 [9] | Android/Family Link 앱 관리 [4] | 정보 미확인 (사유: 1차 출처 미확보) | 보호자 Galaxy 기기 원격 관리(One UI 5.1+); 비삼성 폰 보호자는 자녀 기기 대면(`Ask in person`)만 가능 [6] |

---

## 2. 보호자 제어 및 안전 서비스

- **Google (Family Link & Ask Family Link)**:
  - 일일 기기 사용 시간 제한(기기별 적용), 요일별 스케줄, 보너스 시간 부여, 원격 잠금, 앱 허용/차단(차단 시 1분 사전 경고 후 5분 내 반영), Play 결제 승인, 위치 공유를 제공한다 [1].
  - 2026년 12월 1일 미국 영어로 우선 출시한 `Ask Family Link`는 Gemini 기반 채팅 인터페이스로 화면 시간 패턴 요약, 즉시 잠금/취침 시간 변경, School Time·Parent-Managed Contacts 설정 가이드를 제공한다 [10].
  - 13세 미만 Gemini 앱 접근은 부모 옵트인 방식이며, 미성년자 추가 필터를 적용하고 EEA·스위스·영국 감독 계정에서는 제공하지 않는다 [11].
- **Apple (Screen Time iOS 27 & Communication Safety)**:
  - iOS 27 업그레이드 기준 13세 미만 기본 활성화 `Ask to Buy`·`Ask to Browse`, 18세 미만 기본 활성화 `Limit Adult Websites`, 카테고리별 일일 예산 `Time Allowances`(임상·아동발달 연구 기반 연령 가이드 포함), 등교 전·수업 중·하교 후 `Screen Time Schedules`, 연락처 승인 `Allowed Contacts`, 근시 예방 `Screen Distance`를 제공한다 [9][12].
  - `Communication Safety`는 Messages·FaceTime 등에서 노출(nudity)뿐 아니라 잔혹·폭력(gore/violence) 이미지·영상까지 탐지해 개입한다 [9][12].
  - Siri 및 Apple Intelligence(`Writing Assistance`, `Image Creation`) 항목별 허용/차단을 지원한다 [12].
- **Xiaomi**:
  - `Settings > Digital Health and Parental Controls > Parental control`에서 Google Family Link를 연동해 일일/주간 사용 시간, 앱별 제한, 휴식·수업 시간 잠금, 위치를 관리한다 [4].
- **Huawei**:
  - 글로벌 AppGallery 개발자 포털과 Trust Center를 운영하나, 글로벌 Digital Balance 및 Kids Corner 세부 서비스 문서는 `정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인)`이다 [13].
- **Samsung *(공개 문서 기준)***:
  - Samsung Account 가족 그룹 기반 보호자 통제는 One UI 5.1+에서 동작하며 웹 콘텐츠, 앱·게임 연령 등급, 다운로드·구매, 허용 앱(`One UI 9.0+ Allowed apps` / `One UI 8.5 이하 Allowed Samsung apps`), 보호자 PIN을 제어한다 [6].
  - 자녀가 회색(비활성) 앱을 누르면 `Ask in message`(원격) 또는 `Ask in person`(대면 PIN)으로 승인을 요청한다 [6].

---

## 3. 가족 요금제·구독 공유 및 금융·정보 공유

- **Apple**:
  - `Family Sharing`으로 최대 5인과 구독(Apple Music, Apple TV, Apple Arcade, Apple Fitness+, Apple News+, iCloud+) 및 App Store 구매 항목을 공유하면서도 각자 개인 Apple Account와 프라이버시(사진·파일·추천 이력 분리)를 유지한다 [8][14].
  - `Apple One`은 Individual($21.95/월), Family($27.95/월, 5인 공유·200GB iCloud+), Premier($39.95/월, 5인 공유·2TB iCloud+)를 제공하며 iCloud+ 200GB 이상 요금제에서 Siri AI·Apple Intelligence 확장 접근을 결합한다 [14].
  - 미국 한정으로 용돈·거래 한도 관리(`Apple Cash Family`, 7일 $2,000 한도, Messages 송금)와 가족 공동 신용카드(`Apple Card Family`, 만 13세 이상 참여자 가능)까지 금융 락인을 구축했다 [8].
- **Google**:
  - `Google One` 100GB, `Google AI Plus (2 TB)`, `Google AI Pro (5 TB)` 요금제를 최대 5인과 스토리지 공유 가능하며 AI 요금제에 Gemini 앱 확장 한도·Google Flow·Gemini Notebook 등을 결합한다(일부 AI 기능은 18세 이상 연령 제한 적용 가능) [15].
  - `YouTube TV` 등 가족 그룹 구독은 최대 5인과 공유하되 시청 기록·라이브러리는 개인별 분리된다 [7].
- **Samsung *(공개 문서 기준)***:
  - Samsung Account 가족 그룹 내 `Shared family album`(공유 가족 앨범)을 제공하며 [6], `SmartThings` 앱에서 QR 코드로 가족·친구에게 스마트홈 장소 및 자동화 루틴을 공유할 수 있다 [16]. 자체 유료 통합 가족 구독 번들(Apple One/Google One 유사)은 공개 문서 기준 `정보 미확인 (사유: 해당 지역 문서 없음)`.
- **Xiaomi / Huawei**: 글로벌 통합 가족 구독 요금제 문서는 `정보 미확인 (사유: 해당 지역 문서 없음)`.

---

## 4. 키즈 콘텐츠·키즈 모드 및 기기·웨어러블

- **Samsung Kids**: Android 9.0 이상 갤럭시 단말 빠른 설정 창에서 앱 다운로드 없이 원터치 진입 가능하며, 크로크로·쿠키·리사·바비·레오·핀 캐릭터 기반 미술·음악·코딩 학습 콘텐츠, 일일 놀이시간, 허용 앱·연락처 지정, 사용 활동 내역을 제공한다 [17].
- **Apple Watch For Your Kids**: 아이폰이 없는 자녀에게 셀룰러 Apple Watch(Series 4/SE 이상)를 부모 iPhone으로 설정해 통화·메시지·Find My 위치 공유·Schooltime·신뢰 연락처·활동 시간(13세 미만은 칼로리 대신 활동 분)·일광 노출 시간(`Time in Daylight`, Health Sharing 공유)을 제공한다 [18]. **단, 공식 지원 문서 기준 한국(Korea)·이탈리아 등에서는 미지원이다 [18].**
- **Google (YouTube Kids & Fitbit)**: Family Link는 Android(6.0+), Chromebook(Chrome OS 71+) 및 호환 Fitbit 기기의 위치·감독을 지원한다 [1]. YouTube Kids 웹사이트는 SPA 구조로 세부 정책 본문이 추출되지 않아 상세 기능은 `정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인)`.
- **Xiaomi / Huawei 키즈 워치·키즈 모드**: 글로벌 공식 키즈 워치 세부 지원 문서는 `정보 미확인 (사유: 1차 출처 미확보)`.

---

## 5. 국가별 제공 차이 및 시사점 [해석]

- **확인된 국가별 차이**: Apple Watch For Your Kids는 한국 미지원 [18], Apple Cash/Card Family는 미국 한정 [8], Apple Siri AI는 EU 초기 미제공 [19], Google Gemini 감독 계정은 EEA·스위스·UK 미제공 [11], Google Ask Family Link는 미국 영어 우선 출시 [10], Samsung SmartThings 홈 인사이트 일부 기능은 한국·미국 한정이다 [16].
- [해석] 한국 시장에서 Apple의 `Apple Watch For Your Kids` 미지원과 `Apple Cash Family` 미제공은 삼성 갤럭시 워치 키즈 경험과 삼성 월렛 가족 용돈·교통카드 시나리오가 차별화할 수 있는 명확한 전략적 빈틈이다.
- [해석] 반면 글로벌 차원에서 Apple(`Apple One + iCloud+ + Find My + Family Sharing`)과 Google(`Google One + AI Plus/Pro + Family Link`)은 **클라우드·AI·구독 공유**를 가족 그룹 락인의 핵심 축으로 묶고 있다. 삼성은 `공유 가족 앨범`과 `SmartThings 장소·루틴 공유`라는 가전·모바일 크로스 자산을 보유하고 있으므로, 이를 가족 그룹 중심으로 통합해 체감 락인을 높이는 기획이 유효하다.

---

## 6. 정보 미확인 항목

- **Samsung Account 가족 그룹 최대 구성원 수 및 글로벌 통합 유료 가족 구독 번들 여부**: 정보 미확인 (사유: 1차 출처 미확보)
- **Xiaomi·Huawei 글로벌 자체 가족 그룹·키즈 워치·키즈 모드 공식 사양**: 정보 미확인 (사유: 1차 출처 미확보 및 Huawei 지원 페이지 도달 실패)
- **YouTube Kids 세부 콘텐츠 필터·연령 구간 사양**: 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: JS SPA 본문 미추출)

---

## 7. 출처 목록

### Sources

[1] https://support.google.com/families/answer/7101025 — Get started with Family Link (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[2] https://support.apple.com/en-us/102617 — Create an Apple Account for your child or teen (Apple Support) | 발행일: 2026-12-14 | 원문 열람
[3] https://developer.apple.com/support/age-assurance/ — Age assurance frameworks and updates (Apple Developer Support) | 발행일: 게시일 미표기 | 원문 열람
[4] https://www.mi.com/au/support/guidance/parental_control/ — How to set up and use parental controls on Xiaomi products (Xiaomi Support) | 발행일: 게시일 미표기 | 원문 열람
[5] https://consumer.huawei.com/en/privacy/privacy-statement-huawei/ — Privacy Statement (HUAWEI Global) | 발행일: 게시일 미표기 | 원문 열람
[6] https://www.samsung.com/us/support/answer/ANS10002400/ — Manage Family groups and parental controls with your Samsung Account (Samsung US Support) | 발행일: 2026-12-07 | 원문 열람
[7] https://support.google.com/families/answer/7251139 — Create & manage a shared YouTube TV membership, or family group (Google Help) | 발행일: 게시일 미표기 | 원문 열람
[8] https://www.apple.com/family-sharing/ — Family Sharing (Apple) | 발행일: 게시일 미표기 | 원문 열람
[9] https://www.apple.com/child-safety/ — Child Safety (Apple) | 발행일: 게시일 미표기 | 원문 열람
[10] https://blog.google/innovation-and-ai/technology/families/ask-family-link-parental-controls/ — Ask Family Link: Manage parental controls just by asking (Google Blog) | 발행일: 2026-12-01 | 원문 열람
[11] https://support.google.com/families/answer/16109150?hl=en — Guide your child's Gemini Apps experience (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[12] https://support.apple.com/en-us/105121 — Set up parental controls to manage your child's iPhone or iPad (Apple Support) | 발행일: 게시일 미표기 | 원문 열람
[13] https://developer.huawei.com/consumer/en/appgallery/ — AppGallery (HUAWEI Developers) | 발행일: 게시일 미표기 | 원문 열람
[14] https://www.apple.com/apple-one/ — Apple One (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[15] https://one.google.com/about/plans — Plans & Pricing (Google One) | 발행일: 게시일 미표기 | 원문 열람
[16] https://www.samsung.com/sec/smartthings/app/ — SmartThings 앱 공식 안내 (Samsung 대한민국) | 발행일: 게시일 미표기 | 원문 열람
[17] https://www.samsung.com/sec/apps/samsung-kids/ — Samsung Kids (Samsung 대한민국) | 발행일: 게시일 미표기 | 원문 열람
[18] https://support.apple.com/en-us/109036 — Set up Apple Watch for a family member (Apple Support) | 발행일: 2026-10-27 | 원문 열람
[19] https://www.apple.com/us-edu/store — Education Pricing and Student Discounts (Apple US) | 발행일: 게시일 미표기 | 원문 열람
