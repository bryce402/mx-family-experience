# 경쟁사 가족 서비스 BM

## S1. 자녀 계정 체계

### S1.1 기능 분해 매트릭스

| 세부 기능 | Apple | Google | Xiaomi | Huawei | Samsung *(공개)* |
|---|---|---|---|---|---|
| **13세 미만 전용 자녀 계정** | 지원 (Family Sharing 내 Child Account 필수) [9][10] | 지원 (Family Link 감독 계정, 국가별 기준 연령 적용) [11] | Google 계정·Family Link 연동 [12] | 글로벌 개인정보방침 내 미성년자 처리 규정 [13] | 지원 (13세 미만 필수 가족 그룹 가입) [5] |
| **13~17세 청소년(Teen) 관리** | 18세 미만까지 Child/Teen Account 지원(법정 지역 18세 미만 가족 공유 의무) [7][9] | 기존 계정에 감독 추가 가능 [11] | Google Family Link 연동 [12] | 정보 미확인 (사유: 1차 출처 미확보) | 초대 기반 가족 그룹 가입 가능, 보호자 통제는 자동 미적용(**기본 OFF**) [5] |
| **가족 그룹 최대 인원·제약** | 대표자 포함 6인(초대 5인), 연간 최대 2개 그룹, 동일 국가 필수 [14] | 관리자 포함 6인(초대 5인), 12개월 내 변경 1회, 동일 국가/가구 요건 [11][15] | 정보 미확인 (사유: 글로벌 문서 없음) | 정보 미확인 (사유: 1차 출처 미확보) | 18세 미만 대표자 불가; 최대 인원은 `정보 미확인 (사유: 1차 출처 미확보)` [5] |
| **2단계 인증(2FA) 전화번호** | 대표자·다른 성인 번호 또는 자녀 본인 번호 선택 가능 [9] | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) | 성인/청소년은 2FA 전화번호 등록; 13세 미만은 이메일 인증코드 [5] |

### S1.2 실제 UX 흐름 (설정 경로·단계 수·기본값)
- **Apple (iPhone/iPad 기준, 약 7단계)** [9]: `Settings > Family > Add Member(+) > Create Child Account > Continue > 이름·생년월일 > 성인 확인 > @icloud.com 또는 기존 이메일 > 암호 > 2FA 번호 선택`. **기본값**: 연령 기반 기본 보호 자동 ON; 법정 지역(TX·CA)은 18세 미만 가족 공유 의무 [7][9].
- **Samsung (Galaxy One UI 기준, 약 10단계)** [5]: `Settings > Samsung account > Family > Create family group` 선행 후 `Invite family member > Create child account > 약관 2회 동의 > 신용카드 보안코드(CVV) 검증 > 자녀 정보 > 자녀 이메일 인증코드 > 보호자 통제 설정 > 보호자 PIN 2회 > Done`. **기본값**: 13세 미만 필수 ON, 13~17세 **기본 OFF** [5].
- **Google**: Family Link 앱(Android 6.0+·iOS 16+·Chromebook) 또는 `familylink.google.com`에서 18세 이상 부모 Google 계정으로 생성·감독 연결 [11]. 세부 화면 단계 수는 `정보 미확인 (사유: 세부 생성 화면 문서 미확보)`.
- **Xiaomi / Huawei**: Xiaomi는 Google Family Link 흐름 호출 [12]; Huawei 글로벌 자녀 계정 생성 경로는 `정보 미확인 (사유: 1차 출처 미확보)`.

### S1.3 강점 / 약점
- **Apple**: `Age Range(Child/Teen)` 초기 선택, `Connect Later`, 보호자 번호 2FA 대리 지정으로 온보딩 마찰이 낮다 [9]. 단, 동일 국가 제약이 엄격하다 [14].
- **Google**: 보호자 크로스 플랫폼(iOS/Android/웹) 관리가 강점이나 iOS 자녀 기기 감독은 불가하다 [11].
- **Samsung**: One UI 내 직접 생성이 가능하나 13~17세 기본 OFF, 신용카드 CVV 선행 등록, 자녀 이메일 인증코드 요구로 온보딩 단계가 길다 [5].

### S1.4 규제 정합성
- 미국 TX·CA(18세 미만), 브라질 ECA Digital(16세 이하 보호자 연결), 한국 개인정보보호법(만 14세 미만 법정대리인 동의)은 13세 미만 넘어 청소년 연령대까지 정밀 분기를 요구한다 [7][16][17].

### S1.5 자사 관점 갭
- 삼성의 13세 미만과 13~17세 간 자동 보호 기본값 단절을 해소하고, 관할권별 법정 연령(KR 14세·US/BR 16~18세)에 연동된 "Teen Safety Tier" 기본 보호 자동 적용이 필요하다.

---

## S2. 보호자 통제

### S2.1 기능 분해 매트릭스

| 세부 기능 | Apple | Google | Xiaomi | Huawei | Samsung *(공개)* |
|---|---|---|---|---|---|
| **화면 시간·스케줄** | `Time Allowances`(카테고리 예산+임상 가이드), `Screen Time Schedules`(등교 전/중/후), 즉시 일시정지 [8][10] | 일일 제한(기기별 적용), 요일별 스케줄, 취침·School Time, 보너스 시간 [6][11] | Family Link 연동(일일/주간·휴식·수업 잠금) [12]; 키즈 워치 DND [4] | UK 지원 포털 `Digital Balance` 존재 확인(본문 JS 셸 → 정보 미확인) [18] | 일반 단말은 Google Family Link 병행; US 워치 School Time [2][5] |
| **앱 허용·차단·예외 요청** | `Ask to Buy`, 앱 차단(홈 흐림), iOS 26+ `app exception request` [8][19] | 앱별 차단/허용(1분 경고 후 5분 내 반영), Play 결제 승인 [11] | Family Link 앱 사용 제한 연동 [12] | 정보 미확인 (사유: 소스 도달 실패) | One UI 9.0+ `Allowed apps`(8.5 이하 `Allowed Samsung apps`), `Ask in message`/`Ask in person` [5] |
| **웹·커뮤니케이션·AI 통제** | `Ask to Browse`, `Limit Adult Websites`, `Allowed Contacts`, `Communication Safety`(노출·잔혹·폭력), Siri/Apple Intelligence 항목별 차단 [8] | SafeSearch·Play 등급, Gemini 13세 미만 부모 옵트인+필터(EEA·UK 미제공), **`Ask Family Link` AI 대화형 제어** [6][20] | Family Link 연동 [12] | AI 학습 시 개인정보 제거·거부권 명시 [13] | 웹 필터·연령등급·다운로드 제한; **비삼성 보호자 원격 승인 불가**; Galaxy AI 통제 `정보 미확인` [5] |
| **시력·건강 보호** | `Screen Distance`(근시 예방, 아동 계정 기본 ON) [8] | 정보 미확인 (사유: 1차 출처 미확보) | 키즈 워치 운동·걸음·칼로리 추적 [4] | 키즈 워치 **일광 노출 시간 측정(조도·UV 센서, 근시 예방)** [3] | 정보 미확인 (사유: 1차 출처 미확보) |

### S2.2 실제 UX 흐름 (설정 경로·단계 수·기본값)
- **Apple (iOS 27, 약 4~5단계)** [8]: `Settings > Family > [자녀] > Apps & Websites > Restrictions > Ask to Buy / Filtering`, `Content & Privacy Restrictions > Siri > Writing Assistance / Image Creation`. **기본값**: 13세 미만 `Ask to Buy`·`Ask to Browse`·`Screen Distance` 기본 ON, 18세 미만 `Limit Adult Websites` 기본 ON [8].
- **Google (Family Link 4~6단계 또는 대화형 1단계)** [6][11][21]: `Family Link > 자녀 > Screen time > Time limits > Daily limit ON`, `Controls > Gemini > Gemini Apps > ON/OFF`, 또는 `Ask Family Link` 채팅 1단계 제어. **기본값**: Play Age Signals 기본 OFF, 13세 미만 Gemini 기본 OFF [20][21].
- **Samsung (Galaxy One UI 4~7단계)** [5]: `Settings > Samsung account > Family > [자녀] > Allowed apps (One UI 9.0+)`. 청소년 통제는 청소년 기기에서 직접 `더보기(⋮) > Turn on parental controls > 부모 암호 > PIN` 7단계.
- **Xiaomi (약 5단계)** [12]: `Settings > Digital Health and Parental Controls > Parental control > Family Link 연동`.

### S2.3 강점 / 약점
- **Apple**: 웹 승인·유해 미디어 차단·시력 보호·AI 차단이 단일 `Family` 허브와 기본 ON으로 완결되어 완성도가 가장 높다 [8].
- **Google**: `Ask Family Link` 자연어 제어와 iOS 보호자 앱 지원이 탁월하나, 일일 시간 제한이 기기별 중복 적용(2시간 설정 시 기기당 2시간)되는 한계가 있다 [6][11].
- **Samsung**: One UI 9.0의 `Allowed apps` 확장은 큰 진전이나 비삼성 폰 보호자의 원격 승인 부재(`Ask in person` 한정)와 Google Family Link 이중 설정 피로도가 약점이다 [5].

### S2.4 규제 정합성
- EU의 TikTok 19.1억 유로 제재(중독적 설계·야간 이용 차단)와 텍사스 Roblox 합의(13세 미만 기본 화면 시간·성인-아동 대화 제한)는 Apple(`Allowed Contacts`·`Screen Time Schedules`)과 Google(`School Time`·`Ask Family Link`) 방향과 정확히 맞닿아 있다 [8][22][23].

### S2.5 자사 관점 갭
- ① **비삼성 보호자용 웹/크로스 플랫폼 원격 승인 채널** ② **Galaxy AI 기능별 미성년자 차단 토글** ③ **Samsung Parental Controls와 Google Family Link 간 역할 통합 UX**가 핵심 과제다.

---

## S3. 가족 요금제·구독 공유 및 가족간 정보 공유

### S3.1 기능 분해 매트릭스 (요금제·구독 공유)

| 세부 기능 | Apple | Google | Xiaomi | Huawei | Samsung *(공개)* |
|---|---|---|---|---|---|
| **통합 가족 구독 공유 구조** *(세부 가격은 `live/promotions-marketing.md` 1장 참조)* | Apple One Family/Premier (최대 5인 공유, 개인 프라이버시 분리) [24] | Google One 100GB·AI Plus·AI Pro (최대 5인 스토리지 공유; 일부 AI 기능 18+ 제한) [25][26] | 정보 미확인 (사유: 해당 지역 문서 없음) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 해당 지역 문서 없음) |
| **앱·콘텐츠 구매 공유** | `Purchase Sharing`(개별 항목 숨기기 가능) [14] | 가족 그룹 기반 Play·YouTube 구독 공유 [15] | 정보 미확인 (사유: 해당 지역 문서 없음) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) |
| **가족 금융·용돈 기능** | `Apple Cash Family` + `Apple Card Family`(13세 이상 참여자, 미국 한정) [14] | Google Wallet for kids (도움말 목차 확인, 세부 원문 미열람 → 정보 미확인) [20] | 정보 미확인 (사유: 해당 지역 문서 없음) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) |

### S3.1-B 가족간 정보 공유 서비스

| 회사 | 서비스·기능명 | 분류 라벨 | 공유 대상 정보 및 특징 (1차 출처 확인) |
|---|---|---|---|
| **Apple** | Family Sharing 구매·구독·iCloud+ 공유 | `가족 전용` | 최대 5인과 구독·스토리지 공유, 개인 파일·사진·추천 이력은 철저히 분리 [14][24] |
| **Apple** | Find My 위치 공유 및 도착/이탈 맞춤 알림 | `가족 외에도 사용 가능` | 가족 기기 오프라인 위치·Precision Finding 및 학교/집 도착·이탈 자동 알림 [14] |
| **Apple** | Apple Cash Family / Apple Card Family | `가족 전용` | 자녀 잔액·거래 열람, 송금 대상 제한, 가족 공동 카드 지출 한도(미국 한정) [14] |
| **Apple** | Health Sharing (`Time in Daylight` 등) | `가족 외에도 사용 가능` | 부모가 Health 앱에서 자녀 Apple Watch의 일광 노출 시간 등 건강 지표 확인 [27] |
| **Google** | Family Link 위치 공유 | `가족 전용` | 부모가 Family Link 앱에서 자녀 Android·호환 Fitbit·Galaxy Watch for Kids 위치 확인 [2][11] |
| **Google** | Google One 스토리지 공유 (Photos·Drive·Gmail) | `가족 전용` | 최대 5인과 총 클라우드 용량 공유(개인 파일 분리) [25] |
| **Google** | Google 가족 그룹 기본 프로필·구독 공유 | `가족 전용` | 이름·사진·이메일 확인 및 YouTube TV 등 구독 공유(시청 기록 분리) [15] |
| **Xiaomi** | Xiaomi Kids 앱 가족 그룹 채팅·안전구역 위치 공유 | `가족 전용` | 키즈 워치 1대에 여러 부모 바인딩 시 가족 그룹 채팅 자동 생성 + 홈/학교 안전구역 알림 + Shoot-to-Position [4] |
| **Huawei** | HUAWEI FamCare 안전구역·SOS 위치 사진 공유 | `가족 전용` | WATCH KIDS 4 Pro 9중 AI 측위·안전구역 이탈 알림·SOS 시 현재 위치 사진 자동 전송 [3] |
| **Samsung** | Shared family album (공유 가족 앨범) | `가족 전용` | Samsung Account 가족 그룹 구성원이 가족 사진·추억을 함께 보관·공유 [5] |

### S3.2 실제 UX 흐름 (설정 경로·단계 수·기본값)
- **Apple Family Sharing / Apple One** [14][25]: `Settings > [내 이름] > Family > +(Invite Others)` (3단계). **기본값**: 대표자 수동 설정, iCloud+ 개인 사진·파일 기본 비공개.
- **Google 가족 그룹** [15]: `프로필 > Settings > Family sharing > Manage > Create a family group > Confirm > 초대` (6단계). **기본값**: 개인 시청 기록 비공유.
- **Samsung 공유 가족 앨범** [5]: 가족 그룹 생성 후 공유 가족 앨범 이용.

### S3.3 강점 / 약점
- **Apple**: 구독+위치+건강+금융 4축 결속으로 이탈 비용이 가장 높다 [14][24][27].
- **Google**: 클라우드와 생성형 AI 한도(`AI Plus/Pro`)를 가족 스토리지와 결합했다 [25].
- **Samsung**: `공유 가족 앨범`을 제공하나 [5], 구독·위치·건강·금융을 아우르는 단일 "삼성 가족 허브"로 통합되지 않아 락인 체감이 약하다.

### S3.4 규제 정합성
- Apple·Google 모두 가족 공유 시에도 개인 이력·파일을 분리해 미성년자 데이터 분리 원칙을 지키며, Google AI 구독은 18+ 연령 제한 가능성을 명시한다 [14][15][25][26].

### S3.5 자사 관점 갭
- 갤러리(공유 가족 앨범)·Samsung Health·Samsung Wallet·가족 위치/안전 기능을 `Samsung Account > Family` 단일 허브 아래 가족 카드로 통합해 체감 락인을 극대화할 필요가 있다.

---

## S4. 키즈 콘텐츠·키즈 모드

### S4.1 기능 분해 매트릭스

| 세부 기능 | Apple | Google | Xiaomi | Huawei | Samsung *(공개)* |
|---|---|---|---|---|---|
| **OS 내장 키즈 샌드박스** | 별도 런처 대신 Setup Assistant 필수 앱 선별 + Screen Time 단일 체계 [10] | Google Kids Space (세부 원문 미확보 → 정보 미확인) | 정보 미확인 (사유: 글로벌 문서 없음) | Kids Corner (글로벌 공식 지원 원문 미확보 → 정보 미확인) | 자녀 독립 단말용 OS 키즈 모드 공개 문서 `정보 미확인 (사유: 1차 출처 미확보)` |
| **큐레이션 키즈 앱/콘텐츠** | App Store `Kids`(11세 이하) + `Apple Arcade`(무광고·무인앱결제 200+ 게임) [10][24] | Play `Teacher Approved` (Galaxy Watch for Kids 20+ 앱 포함) [1][28] | 정보 미확인 (사유: 글로벌 문서 없음) | 정보 미확인 (사유: 1차 출처 미확보) | Galaxy Store 키즈 큐레이션 전용 프로그램 `정보 미확인 (사유: 1차 출처 미확보)` |

### S4.2 실제 UX 흐름 (설정 경로·단계 수·기본값)
- **Apple Setup Assistant** [10]: 초기 설정에서 필수 앱·권장 세트·선택 앱만 활성화 후 성장에 따라 추가.

### S4.3 강점 / 약점
- **Apple**: 무광고·무인앱결제 `Apple Arcade`와 App Store Kids로 유료 안심 콘텐츠 생태계를 완성했다 [10][24].
- **Samsung**: 자녀 독립 기기 대상의 연령 단계별 앱 큐레이션·성장 전환(Graduation) UX가 공개 문서상 확인되지 않는다.

### S4.4 규제 정합성
- 무광고·무인앱결제·교사 검증 앱 구조는 브라질 ECA Digital(루트박스·상업적 착취 금지) 및 EU DSA(상업적 문해력 보호)와 정합성이 높다 [16][28][29].

### S4.5 자사 관점 갭
- 자녀 독립 단말용 연령 단계별(초등→청소년) 보호 모드와 Galaxy Store 내 "무광고·검증 키즈 앱" 배지를 결합해 안심 콘텐츠 생태계를 구축할 필요가 있다.

---

## S5. 기기·웨어러블 (키즈 워치 전면 비교)

### S5.1 기능 분해 매트릭스

| 세부 기능 | Apple (`Apple Watch For Your Kids`) | Samsung + Google (`Galaxy Watch for Kids`) | Huawei (`HUAWEI WATCH KIDS 4 Pro`) | Xiaomi (`Xiaomi Smart Kids Watch`) |
|---|---|---|---|---|
| **지원 기기·통신** | Series 4 / SE 이상 셀룰러(eSIM) [27] | Galaxy Watch7 LTE(eSIM, Wear OS 5+) [1][2] | 4G VoLTE(로밍 지원)·5 ATM 수영 모드 [3] | 4G/2 ATM 생활방수·900mAh 배터리 [4] |
| **보호자 앱·호환성** | 부모 iPhone(Family Sharing 필수) [27] | 부모 **갤럭시 폰(One UI 5.1+)** + Galaxy Wearable + **Google Family Link** [1][2] | `HUAWEI FamCare` 앱 [3] | `Xiaomi Kids App` (Android 6.0+ 및 **iOS 12.0+ 호환**) [4] |
| **계정 요건** | 부모·자녀 Apple Account [27] | 부모·자녀 **Samsung Account + Google Account 이중 계정 모두 필요** [2] | HUAWEI ID / FamCare [3] | Xiaomi Kids 앱 바인딩 [4] |
| **카메라·통화·안전** | 통화·메시지·Find My·Schooltime·신뢰 연락처·일광 시간 [27] | 통화·문자·위치·School Time·측면 버튼 5회 SOS·20+ Teacher Approved 앱 [1][2] | **5MP HD 영상통화(MeeTime)**·9중 AI 측위·안전구역·원버튼 SOS(위치 사진 자동 촬영)·야간 LED·일광 측정·TÜV 인증 [3] | **2MP 영상통화·Shoot-to-Position**·안전구역·가족 그룹 채팅·15초 음성메시지·DND·폐쇄형 OS·AES-256 [4] |
| **한국(KR) 지원 여부** | **한국 미지원 명시** [27] | **미국 한정 (한국 미지원)** [1][2] | 글로벌 모델(한국 공식 출시 미확인) [3] | 글로벌 모델(한국 공식 출시 미확인) [4] |

### S5.2 실제 UX 흐름 (설정 경로·단계 수·기본값)
- **Apple Watch For Your Kids (약 9단계)** [28]: `워치 전원 > 부모 iPhone 근접 > Set Up for a Family Member > 카메라 페어링 > 암호 > 자녀 선택 > Ask to Buy > 셀룰러/Wi-Fi > 기능 선택 > 공유 연락처·Schooltime`. 심전도·수면·혈중산소·국제 로밍 기본 비활성.
- **Samsung Galaxy Watch for Kids (약 10단계)** [2]: `부모 갤럭시 폰 Galaxy Wearable 앱 > Next > 워치 선택 > 번호 확인 > Start setup for your child > Google 계정 선택 > 자녀 계정 선택/생성 > eSIM 개통 > Family Link에서 School time·연락처·위치 설정`.
- **Xiaomi / Huawei**: 전용 앱(`Xiaomi Kids App` / `HUAWEI FamCare`) 페어링 구조 [3][4]; 세부 화면별 단계 수는 `정보 미확인 (사유: 1차 출처 미확보)`.

### S5.3 강점 / 약점
- **Samsung (`Galaxy Watch for Kids`)**: Wear OS 기반 20+ Teacher Approved 앱과 School Time·SOS를 갖췄으나 [1], **① 미국 한정(한국 미지원)** **② 부모 갤럭시 폰 필수** **③ 부모·자녀 모두 Samsung + Google 이중 계정 생성 필요**라는 3중 장벽이 있다 [2].
- **Huawei / Xiaomi**: 전면 카메라 영상통화, AI 다중 측위, 가족 그룹 채팅, iOS 호환(Xiaomi), EU GDPR 3중 보안·일광 측정(Huawei) 등 **초등 저학년 부모가 가장 원하는 안전·소통 기능**을 독립 워치에 집중했다 [3][4].

### S5.4 규제 정합성
- Apple(13세 미만 활동 분·18세 미만 의료 지표 제한), Huawei(EU GDPR 3중 보안·TÜV·FDA 소재 인증), Xiaomi(3자 권한 차단 폐쇄형 OS·AES-256) 모두 아동 하드웨어·데이터 안전 규제를 제품 마케팅 포인트로 전환했다 [3][4][27].

### S5.5 자사 관점 갭
- **Apple Watch For Your Kids와 Samsung Galaxy Watch for Kids 모두 한국 미지원** 상태다. 삼성 MX사업부가 `Galaxy Watch for Kids`를 한국 통신 3사와 연계해 선제 출시하고, **Samsung·Google 이중 계정 마찰 축소 및 비삼성 보호자 지원(또는 간편 웹 관리)**을 해결하면 한국 초등학생 첫 스마트기기 시장을 압도적으로 선점할 수 있다.

---

## S6. 보호자 동의·온보딩 플로우

### S6.1 기능 분해 매트릭스

| 세부 기능 | Apple | Google | Xiaomi | Huawei | Samsung *(공개)* |
|---|---|---|---|---|---|
| **초기 기기 셋업 통합 온보딩** | `Setup Assistant`에서 `Child/Teen` + 필수 앱 선별 + `Connect Later` [9][10] | Android 초기 셋업 시 Family Link 계정 로그인 [11] | 단말 `Digital Health` 11단계 Google 연동 [12] | 정보 미확인 (사유: 1차 출처 미확보) | 가족 그룹 선행 → 자녀 계정(CVV + 이메일 코드 + PIN) [5] |
| **성인/보호자 본인확인** | 신용카드·정부 신분증 등(지역별 상이) [7][9] | 18세 이상 부모 Google 계정 [11] | 부모 Google 계정·암호 [12] | 정보 미확인 (사유: 1차 출처 미확보) | 부모 Samsung Account + **신용카드 CVV** [5] |
| **중대 변경 재동의·철회** | `PermissionKit(Significant Change)` + `RESCIND_CONSENT` [7] | Family Link에서 앱·Gemini 언제든 OFF [11][20] | `About Supervision` 감독 중단 [12] | 정보 미확인 (사유: 1차 출처 미확보) | 허용 앱 토글 해제 시 숨김 [5] |

### S6.2 실제 UX 흐름
- **Apple (약 7단계)** [9]: `Age Range(Child/Teen) > Connect Now/Later > 부모 기기 생성 > 생년월일·성인 확인 > 이메일·암호 > 2FA 번호 > 완료`.
- **Samsung (약 10단계)** [5]: `가족 그룹 생성 > Create child account > 약관 2회 > 신용카드 CVV > 자녀 정보 > 자녀 이메일 코드 > 보호자 통제 > PIN 2회 > 완료`.
- **Xiaomi (약 11단계)** [12]: `Digital Health > Parental control > Let's do it > 자녀 로그인 > 부모 Google 로그인 > 자녀 암호 확인 > 완료`.

### S6.3 강점 / 약점
- **Apple**: `Connect Later`로 기기를 먼저 안전하게 열어주는 유연성이 강점이다 [9].
- **Samsung**: 단일 신용카드 CVV 검증과 자녀 이메일 사전 준비 요건이 온보딩 이탈을 유발한다 [5].

### S6.4 규제 정합성
- 브라질 ANPD 가이드(포용성·비차별: 단일 인증 수단 배제 금지) 및 한국 개인정보보호법(휴대전화 문자 확인 등) 기준에 맞춰 신용카드 외 대체 성인 인증 수단이 필요하다 [16][17].

### S6.5 자사 관점 갭
- OOBE 중 `자녀용 기기` 원스톱 분기(`나중에 가족 연결` 포함)와 지역별 대체 성인 인증(한국 휴대폰 본인인증·EU/BR 신원지갑) 도입이 필요하다.

---

## S7. 사후 관리 (활동 리포트·데이터 열람·삭제·이관)

### S7.1 기능 분해 매트릭스

| 세부 기능 | Apple | Google | Xiaomi | Huawei | Samsung *(공개)* |
|---|---|---|---|---|---|
| **활동 리포트 조회** | Screen Time 기기·앱 사용 및 예산 모니터링 [8][10] | Family Link 앱별 시간 + **`Ask Family Link` 대화형 패턴 요약** [6][11] | Digital Health 통계 + 키즈 워치 운동 데이터 [4][12] | 정보 미확인 (사유: 소스 도달 실패) | 일반 단말 자체 활동 리포트 `정보 미확인 (사유: 1차 출처 미확보)` |
| **자녀 계정 삭제·권리행사** | 부모 iPhone에서 자녀 암호 리셋·`account.apple.com` 관리 [9][10] | Family Link 관리 + `Ask Family Link` 채팅 기록 열람·삭제 [6] | `About Supervision > Stop supervision` [12] | `Privacy Questions` 권리행사 [13] | **웹(`account.samsung.com`)에서 자녀 계정 직접 로그인 후 삭제** [5] |
| **성년 도래 시 자동 전환** | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) | 정보 미확인 (사유: 1차 출처 미확보) |

### S7.2 실제 UX 흐름
- **Samsung** [5]: 성인 제거는 기기 설정 4단계(`Settings > Samsung account > Family > 구성원 > Profile info > Remove`), 자녀 계정 삭제는 웹 전환 5단계(`account.samsung.com > 자녀 로그인 > Profile > Manage Samsung account > Delete account`).
- **Google `Ask Family Link`** [6]: 부모가 채팅 기록을 언제든 열람·삭제 가능하며 자녀 데이터는 AI 학습 미사용 기본 적용.

### S7.3 강점 / 약점
- **Google**: 활동 리포트를 대화형 인사이트로 전환했다 [6].
- **Samsung**: 자녀 계정 삭제 시 웹 강제 이탈과 자녀 자격증명 로그인 요구는 보호자 사후 관리 UX의 명백한 단절이다 [5].

### S7.4 규제 정합성
- 한국 개인정보보호법(만 14세 미만은 법정대리인이 열람·삭제를 직접 행사)과 미국 COPPA 개정 기조상 부모 기기 내 마찰 없는 삭제·철회 경로가 중요하다 [17][30].

### S7.5 자사 관점 갭
- 자녀 계정 삭제·데이터 내보내기·암호 리셋·성년 자동 전환을 부모 기기 `Settings > Samsung account > Family` 인앱에서 완결하도록 개선해야 한다.

---

## 8. 종합 스코어카드

> **루브릭 (1~5점 만점, 공개 1차 출처 확인 사양 기반 평가; Huawei 스마트폰 제어는 원문 도달 실패로 키즈 워치 확인분 포함 보수 표기)**

| 평가 차원 | Apple | Google | Samsung *(공개)* | Xiaomi | Huawei |
|---|---|---|---|---|---|
| **기능 완성도** | 5.0 | 4.5 | 3.2 | 3.0 *(키즈 워치 반영)* | 3.0 *(워치 강점 / 스마트폰 미확인)* |
| **기본값 강도** | 5.0 | 4.0 | 3.0 | 2.8 | 정보 미확인 (사유: 스마트폰 원문 도달 실패) |
| **보호자 편의** | 4.5 | 5.0 | 2.5 | 3.3 *(iOS 워치앱 호환)* | 정보 미확인 (사유: 스마트폰 원문 도달 실패) |
| **규제 선제성** | 5.0 | 4.5 | 2.5 | 2.5 | 3.0 *(EU GDPR 워치 인증)* |
| **생태계 락인** | 5.0 | 4.0 | 3.5 | 2.5 | 3.0 |
| **종합 평균** | **4.9** | **4.4** | **2.9** | **2.8** | **부분 평가 (스마트폰 커버리지 공백)** |

---

## 9. 자사 보완 과제 체크리스트

### P0 — 규제 대응
- [ ] **OS·Galaxy Store 연령 보증 신호 체계 정립**: US(CA 2027-01-01·TX)·BR(ECA Digital)·SG(IMDA)·ID·UAE 대응 [7][16][21]
- [ ] **13~17세 청소년(Teen) 기본 보호 자동화**: 관할권별 법정 연령(KR 14세·US/BR 16~18세) 연동 기본 ON 적용 [5][17]
- [ ] **보호자 동의 철회 및 중대 변경 재동의 플로우**: 앱 철회 즉시 차단 및 개발자 알림 규격 [7]
- [ ] **Galaxy AI 미성년자 보호 정책·토글 공개**: 연령별 생성형 AI 차단 및 자녀 데이터 AI 미학습 명문화 [6][8][20]

### P1 — 보호자 UX 및 가족 락인 강화
- [ ] **한국(KR) `Galaxy Watch for Kids` 출시 및 이중 계정 마찰 축소**: Apple·삼성 모두 비어 있는 한국 키즈 워치 시장 선점 [1][2][27]
- [ ] **비삼성 폰 보호자용 원격 승인 채널**: 웹 포털 또는 크로스 플랫폼 승인 제공(Xiaomi Kids 앱 iOS 호환 참조) [4][5]
- [ ] **단일 "삼성 가족 허브" 통합**: 공유 가족 앨범 + 자녀 안전/위치 + Galaxy Watch + 가족 혜택 통합 [5]
- [ ] **자녀 계정 온보딩·사후 관리 마찰 제거**: 신용카드 외 지역별 성인 인증 대안, OOBE `자녀용 기기` 분기, 부모 기기 인앱 자녀 계정 삭제 완결 [5][16][17]

---

## 10. 정보 미확인 항목

- **Huawei 스마트폰 `Digital Balance` 본문·`Kids Corner`·AppGallery 연령 기준(`doc/app/50125`)**: 정보 미확인 (사유: 소스 도달 실패 — SPA JS 셸)
- **Samsung Galaxy AI 미성년자 제한 사양·가족 그룹 최대 인원·한국 고객지원(`samsungsvc.co.kr` HTTP 502)**: 정보 미확인 (사유: 1차 출처 미확보 및 서버 점검)
- **전 사(5사) 자녀 계정 성년 도래 시 자동 졸업·데이터 이관 UX 상세**: 정보 미확인 (사유: 1차 출처 미확보)

---

## 11. 출처 목록

### Sources

[1] https://news.samsung.com/us/how-to-use-new-samsung-galaxy-watch-experience-for-kids-unpacked2025/ — How to Use the New Galaxy Watch Experience for Kids (Samsung US Newsroom) | 발행일: 2025-01-22 | 원문 열람
[2] https://support.google.com/families/answer/15843593?hl=en — Set up Galaxy Watch for Kids (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[3] https://consumer.huawei.com/en/wearables/k4-pro/ — HUAWEI WATCH KIDS 4 Pro (HUAWEI Global) | 발행일: 게시일 미표기 | 원문 열람
[4] https://www.mi.com/global/product/xiaomi-smart-kids-watch/ — Xiaomi Smart Kids Watch (Xiaomi Global) | 발행일: 게시일 미표기 | 원문 열람
[5] https://www.samsung.com/us/support/answer/ANS10002400/ — Manage Family groups and parental controls with your Samsung Account (Samsung US Support) | 발행일: 2026-12-07 | 원문 열람
[6] https://blog.google/innovation-and-ai/technology/families/ask-family-link-parental-controls/ — Ask Family Link: Manage parental controls just by asking (Google Blog) | 발행일: 2026-12-01 | 원문 열람
[7] https://developer.apple.com/support/age-assurance/ — Age assurance frameworks and updates (Apple Developer Support) | 발행일: 게시일 미표기 | 원문 열람
[8] https://support.apple.com/en-us/105121 — Set up parental controls to manage your child's iPhone or iPad (Apple Support) | 발행일: 게시일 미표기 | 원문 열람
[9] https://support.apple.com/en-us/102617 — Create an Apple Account for your child or teen (Apple Support) | 발행일: 2026-12-14 | 원문 열람
[10] https://www.apple.com/child-safety/ — Child Safety (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[11] https://support.google.com/families/answer/7101025 — Get started with Family Link (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[12] https://www.mi.com/au/support/guidance/parental_control/ — How to set up and use parental controls on Xiaomi products (Xiaomi Support) | 발행일: 게시일 미표기 | 원문 열람
[13] https://consumer.huawei.com/en/privacy/privacy-statement-huawei/ — Privacy Statement (HUAWEI Global) | 발행일: 게시일 미표기 | 원문 열람
[14] https://www.apple.com/family-sharing/ — Family Sharing (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[15] https://support.google.com/families/answer/7251139 — Create & manage a shared YouTube TV membership, or family group (Google Help) | 발행일: 게시일 미표기 | 원문 열람
[16] https://www.inplp.com/publications/brazil-s-eca-digital-is-child-safety-now-a-product-requirement — Brazil's ECA Digital: Is Child Safety Now a Product Requirement? (INPLP) | 발행일: 2026-10-08 | 원문 열람
[17] https://edu.moleg.go.kr/html.do?menu_code=0733 — 법제처 개인정보 처리방침(만 14세 미만 아동 처리·권리행사 기준) | 발행일: 2025-07-07 | 원문 열람
[18] https://consumer.huawei.com/uk/support/article/en-gb15834823/ — Set a healthy screen-time balance for your children with Digital Balance (HUAWEI Support UK) | 발행일: 게시일 미표기 | 원문 일부만 열람
[19] https://support.apple.com/en-us/105055 — Approve what your child can purchase and download with Ask to Buy (Apple Support) | 발행일: 2026-09-14 | 원문 열람
[20] https://support.google.com/families/answer/16109150?hl=en — Guide your child's Gemini Apps experience (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[21] https://developer.android.com/blog/posts/delivering-safer-age-appropriate-experiences-on-google-play?hl=ko&auto_signin=false — Google Play에서 더 안전하고 연령에 적합한 환경 제공 (Android Developers' Blog) | 발행일: 게시일 미표기 | 원문 열람
[22] https://digital-strategy.ec.europa.eu/en/news/commission-fines-tiktok-eur191-billion-breaching-digital-services-act — Commission fines TikTok €1.91 billion for breaching the Digital Services Act (European Commission) | 발행일: 2026-12-17 | 원문 열람
[23] https://www.texasattorneygeneral.gov/news/releases/attorney-general-paxton-secures-75-million-settlement-roblox-protect-children-online-exploitation — Attorney General Paxton Secures $75 Million Settlement with Roblox (Texas OAG) | 발행일: 2026-12-23 | 원문 열람
[24] https://www.apple.com/apple-one/ — Apple One (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[25] https://one.google.com/about/plans — Plans & Pricing (Google One) | 발행일: 게시일 미표기 | 원문 일부만 열람
[26] https://blog.google/products-and-platforms/products/google-one/google-ai-subscriptions/ — Google AI subscription updates from Google I/O 2026 (Google Blog) | 발행일: 2026-05-19 | 원문 열람
[27] https://support.apple.com/en-us/109036 — Set up Apple Watch for a family member (Apple Support) | 발행일: 2026-10-27 | 원문 열람
[28] https://support.google.com/googleplay/android-developer/answer/9893335 — Google Play Families Policies (Play Console Help) | 발행일: 게시일 미표기 | 원문 열람
[29] https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-protection-minors — Commission publishes guidelines on the protection of minors (DSA) | 발행일: 2025-07-14 | 원문 열람
[30] https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule — Federal Register:: Children's Online Privacy Protection Rule (90 FR 16918) | 발행일: 2025-04-22 | 원문 열람

---

## 문서 정보

> **문서 성격**: 기존 서비스 조사와 벤치마크 딥다이브를 단일 상시 최신 문서로 통합했다. 자녀 계정·보호자 통제·가족 공유·키즈 콘텐츠·키즈 워치·온보딩·사후 관리 관련 신규 변경분이 센싱되면 기존 본문을 `live/history/`에 백업한 뒤 해당 축(S1~S7)만 자동 갱신한다.

- **파이프라인**: `mx-family-experience`
- **최종 갱신 시각 (UTC / KST)**: `2026-12-25T04:38:43Z` / `2026-12-25 13:38 KST`
- **최신 반영 변경 로그**: `changelog/2026-12-25-initial.md` *(전체 변경 이력: `changelog/CHANGELOG.md`)*
- **전담 범위**: S1~S7 기능·UX 경로·가족간 정보 공유·키즈 워치·스코어카드·P0/P1 자사 갭 체크리스트 *(구독 가격·프로모션은 `live/promotions-marketing.md`, 규제 9축은 `live/regulatory-matrix.md` 전담)*
- **대상 제품·조직**: 삼성전자 MX사업부 — Galaxy 스마트폰·태블릿·워치 및 삼성 서비스
- **감시 대상**: Apple, Google, Xiaomi, Huawei (+ 자사 비교 기준 Samsung 공식 공개 문서) | **제외**: `CN`
- **사실·의견 구분**: 경쟁사·규제 현황 및 자사 기능은 공개 1차 출처 기반 사실이며, 포지션 평가·시사점·스코어카드·추진 과제는 공개 자료 기반 기획 의견이다.
