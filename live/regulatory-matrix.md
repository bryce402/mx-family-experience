# 경쟁사 규제대응 현황

## 1. 9개 규제 축별 경쟁사 최신 대응 매트릭스

### 축 1. 연령 확인·연령 보증 (Age Assurance)
> **규제 요약**: 브라질 ECA Digital(제9·12조), 미국 주별 법안(TX·CA), 영국 OSA, EU DSA 가이드라인, 텍사스 Roblox 합의는 단순 자기신고를 배제하고 프라이버시 보호형 연령 보증 및 OS·앱스토어 연령 신호 API를 요구한다 [3][4][10][11][12].

| 회사 | 최신 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | `Google Play Age Signals API`를 브라질에 우선 출시 후 호주·캐나다·글로벌로 확대; 생년월일 대신 연령대(예: 16~17세)를 앱과 공유하며 Family Link에서 중앙 관리(기본 비공유) [7]. 혼합 연령 앱에는 중립적 연령 화면 요구 [13]. |
| **Apple** | `Declared Age Range API`(iOS 26~27) 제공. 텍사스(2026-06-04)·캘리포니아(2027-01-01) 신규 18세 미만 계정은 보호자 연령 확인 및 자동 연령 범주 공유, 브라질은 동의 기반 공유, 인도네시아·UAE 신규 요건 예정 [4]. iOS 26.5부터 확인 수단(카드/ID)을 숨기고 단일 `confirmed` 값만 반환 [4]. 한국은 Ask to Buy 승인 후 별도 연령 확인 안내 [14]. |
| **Xiaomi** | 글로벌 단말 보호자 통제는 Google 계정·Family Link 연동에 의존하며, 자체 OS 연령 보증 API는 확인되지 않음 [15]. |
| **Huawei** | AppGallery 개발자 포털을 운영하나 세부 연령 보증 API·연령 등급 심사 문서는 `정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인)` [16]. |
| **Samsung *(공개)*** | 미국 지원 문서 기준 13세 미만 자녀 계정 생성 시 보호자 신용카드 보안코드(CVV) 확인 요구 [5]. 개발자용 자체 OS·Galaxy Store 연령 신호 API 공개 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |

### 축 2. 보호자 동의 획득·철회·재동의
> **규제 요약**: 한국 개인정보보호법(만 14세 미만 법정대리인 동의), 미국 COPPA(16 CFR Part 312)·TX/CA 주법, 브라질 ECA Digital(16세 이하 보호자 연결)은 검증 가능한 보호자 동의·재동의·철회 경로를 요구한다 [4][10][17][18][19].

| 회사 | 최신 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Family Link를 통해 13세 미만(국가별 기준 상이) 자녀 계정 생성·기존 계정 감독 추가, Play 결제 승인 및 Gemini 앱 옵트인 동의·언제든 철회 제공 [20][21]. |
| **Apple** | 13세 미만(법정 지역은 18세 미만) Family Sharing 가입 및 성인 확인 필수 [4][22]. `PermissionKit`의 `Significant Change API`(iOS 26.2+)로 앱 중대 변경 시 보호자 재동의 요청, 동의 철회 시 앱 실행 차단 및 서버 알림(`RESCIND_CONSENT`) 전송 [4]. `Ask to Buy`로 다운로드·인앱결제 승인 [14]. |
| **Xiaomi** | 단말 설정에서 보호자 Google 계정 로그인·비밀번호·자녀 비밀번호 확인으로 감독 연결하며 `About Supervision`에서 감독 중단 가능 [15]. 글로벌 `Xiaomi Smart Kids Watch`는 전용 `Xiaomi Kids App`(Android/iOS)으로 보호자 바인딩·연락처 관리 [23]. |
| **Huawei** | 글로벌 개인정보처리방침에 미성년자 처리 조항을 두며, `HUAWEI WATCH KIDS 4 Pro`는 `HUAWEI FamCare` 앱을 통한 보호자 관리 지원 [24][25]. 스마트폰 보호자 동의·재동의 UX 세부 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |
| **Samsung *(공개)*** | 13세 미만 자녀 계정 생성 시 `Child Privacy Disclosure` 동의 + 신용카드 CVV 검증 + 자녀 이메일 인증코드 + 보호자 PIN 필수 [5]. One UI 9.0+ `Allowed apps`에서 `Ask in message`/`Ask in person` 승인·해제 지원 [5]. 13~17세는 기본 OFF이며 중대 변경 재동의 API는 `정보 미확인 (사유: 1차 출처 미확보)` [5]. |

### 축 3. 아동 데이터 수집·보관·삭제
> **규제 요약**: 한국 법제처 기준(만 14세 미만 열람·삭제는 법정대리인 직접 행사, 14세 이상은 본인 또는 대리인), 미국 COPPA 개정(2025-06-23 발효), EU/브라질 규제는 아동 식별자 최소화·보유 제한·삭제 권리를 강화했다 [10][11][17][19].

| 회사 | 최신 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Play Families 정책으로 아동 전용 앱의 AAID·SIM/Build Serial·BSSID·MAC·SSID·IMEI·IMSI 전송 금지, API 33+ `AD_ID` 권한 금지, 정밀 위치 수집 금지 [13]. Gemini 13세 미만 계정은 활동 보관(`Keep Activity`) 미지원 [21]. |
| **Apple** | `Declared Age Range API`에서 실제 생년월일을 노출하지 않고 연령 범주만 전달하며, iOS 26.5+에서 확인 수단 메타데이터까지 최소화 [4]. Screen Time 내 앱별 프라이버시 권한 제한 제공 [26]. |
| **Xiaomi** | 글로벌 개인정보처리방침(12절)에 미성년자 보호 조항을 두며 [27], `Xiaomi Smart Kids Watch`는 3자 시스템 권한을 차단하는 폐쇄형 OS·AES-256 로컬 암호화·HTTPS/WSS 전송 암호화를 적용 [23]. |
| **Huawei** | 글로벌 개인정보처리방침에 미성년자 처리·`Privacy Questions` 권리행사 경로를 명시하며 [24], `HUAWEI WATCH KIDS 4 Pro`는 Huawei Mobile Cloud의 **EU GDPR 3중 보안(HTTPS·저장 암호화·2FA)**을 명시 [25]. |
| **Samsung *(공개)*** | 성인 가족 구성원 제거는 기기 설정에서 가능하나, **자녀 계정 삭제는 웹 브라우저(`account.samsung.com`)에서 자녀 계정 직접 로그인** 절차를 안내 [5]. |

### 축 4. 광고·프로파일링 제한
> **규제 요약**: EU DSA, 브라질 ECA Digital(제22조), 미국 COPPA는 미성년자 대상 행동 프로파일링 기반 맞춤형 광고를 금지한다 [10][11][17].

| 회사 | 최신 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Play Families 정책에서 아동 대상 앱의 맞춤형 광고 전면 금지, 인증 광고 SDK만 허용, 성인·도박·폭력 광고 노출 금지 [13]. |
| **Apple** | App Store Review Guidelines 및 Kids 카테고리(11세 이하)로 강화된 프라이버시·안전 기준 적용, Apple Arcade는 광고·인앱결제 없음 [28][29][30]. 자체 광고 타깃 제한 세부 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |
| **Xiaomi** | 글로벌 개인정보처리방침에 광고 식별자(GAID/OAID) 처리를 기재하나, 미성년자 계정 자동 차단 사양은 `정보 미확인 (사유: 1차 출처 미확보)` [27]. |
| **Huawei** | AI 학습 시 개인 프로파일 미구축을 명시하나, 미성년자 광고 프로파일링 차단 세부 기준은 `정보 미확인 (사유: 1차 출처 미확보)` [24]. |
| **Samsung *(공개)*** | 삼성 서비스 전반의 미성년자 광고 프로파일링 차단 원문은 `정보 미확인 (사유: 소스 도달 실패 — privacy.samsung.com SPA)`. |

### 축 5. 중독적 설계·스크린타임
> **규제 요약**: EU 집행위는 2026-12-17 TikTok에 중독적 설계 사유로 **19.1억 유로**를 부과하며 무한 스크롤 차단·야간 아동 이용 금지를 명령했고, 텍사스 Roblox 합의(2026-12-23)는 **13세 미만 기본 화면 시간**을 의무화했다 [1][2][3][10][11].

| 회사 | 최신 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Family Link에서 일일 제한·요일별 스케줄·취침·School Time·앱별 제한·보너스 시간·원격 잠금 제공 [20]. `Ask Family Link`(2026-12-01)로 자연어 제어 추가 [8]. `Galaxy Watch for Kids`에서도 Wear OS 5+ School Time 지원 [6]. |
| **Apple** | iOS 27 Screen Time에서 카테고리별 예산(`Time Allowances`+임상 연구 기반 가이드), 등교 전/중/후 `Screen Time Schedules`, 식사 시간 즉시 일시정지, 근시 예방 `Screen Distance`(아동 기본 ON), Apple Watch `Schooltime` 제공 [26][28][31]. |
| **Xiaomi** | 단말 `Digital Health`에서 Family Link 연동으로 일일/주간·휴식·수업 잠금 제공 [15]; `Xiaomi Smart Kids Watch`는 수업·취침 방해금지(DND) 모드 지원 [23]. |
| **Huawei** | UK 공식 지원 포털에 아동 스크린타임용 `Digital Balance` 존재 확인(본문은 JS 렌더링으로 `정보 미확인 (사유: 소스 도달 실패)`) [32]. `HUAWEI WATCH KIDS 4 Pro`는 근시 예방용 일광 노출 시간 측정(조도·UV 센서) 제공 [25]. |
| **Samsung *(공개)*** | 일반 단말 스크린타임은 Google Family Link 병행; 미국 한정 `Galaxy Watch for Kids`는 Family Link 기반 School Time 제공 [6][33]. |

### 축 6. 앱스토어 연령 등급·심사 정책
> **규제 요약**: 싱가포르 IMDA 앱 유통 실행규범, 브라질 ECA Digital(제12조)·ClassInd, 한국 GRAC는 앱스토어 연령 등급 심사 및 미성년자 유해 앱 차단을 요구한다 [10][34][35][36].

| 회사 | 최신 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Play Console `Target Audience` 선언 + IARC 설문 + `Teacher Approved` 프로그램(Galaxy Watch for Kids에도 20+ 앱 제공) + 소셜 앱 안전 안내·개인정보 교환 전 성인 인증 의무 + 익명 채팅 앱 아동 타깃 금지 [13][33][37]. |
| **Apple** | App Review Guidelines(Safety·Kids 11세 이하 큐레이션) 운영 [28][29]. iOS 26+ `app exception request` 및 EU 미등급(Unrated) 앱 차단·대체 스토어 설치 제어 지원 [14][26]. |
| **Xiaomi** | 글로벌 GetApps 연령 등급·아동 심사 기준 공개 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |
| **Huawei** | AppGallery 개발자 포털 및 `Application Age Rating Standard`(2026-10-08 갱신)에서 **브라질 전용 7단계 연령 등급(`AL/A6/A10/A12/A14/A16/A18`, 도박·루트박스 `A18` 제한 및 포르투갈어 기준 `50125-por`)**과 **기타 글로벌 5단계(`3+/7+/12+/16+/18+`)** 심사 기준을 운영 [16][47]. |
| **Samsung *(공개)*** | Galaxy Store 개발자 포털 운영 [38] 및 Samsung Account 보호자 통제에서 앱·게임 연령 등급 제한·다운로드 승인 제공 [5]. Galaxy Store 세부 아동 심사 가이드라인 원문은 `정보 미확인 (사유: 1차 출처 미확보)`. |

### 축 7. AI 기능의 미성년자 보호
> **규제 요약**: EU DSA 가이드라인은 플랫폼 내장 AI 챗봇 안전장치를 권고하며, 브라질 ANPD는 2026년 8월부터 생성형 AI 도구로 미성년자 보호 점검을 확대했다 [10][11].

| 회사 | 최신 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | 13세 미만 Gemini 앱은 부모 Family Link 옵트인 필수, 최초 활성화 이메일 통보, 미성년자 추가 필터(인간 사칭·감정·유해 역할극 차단), `Keep Activity`·`Hey Google`·`Voice Match` 미지원, **EEA·스위스·UK 감독 계정 미제공** [21]. `Ask Family Link` 데이터는 AI 학습 미사용 명시 [8]. Google AI Ultra `Project Genie`는 18세 이상 제한 [39]. |
| **Apple** | Screen Time `Content & Privacy Restrictions > Siri`에서 `Writing Assistance`·`Image Creation` 등 Apple Intelligence 기능별 차단 제공 [26]. `Siri AI`는 13세 미만 제한 설정 적용 및 EU(iOS·iPadOS·watchOS) 초기 미제공 [40]. App Review Guidelines에서 AI 콘텐츠 생성 앱에 남용 방지 의무 적용 [29]. |
| **Xiaomi** | 글로벌 HyperOS·프라이버시 문서 내 미성년자 AI 안전 필터 사양은 `정보 미확인 (사유: 해당 지역 문서 없음)` [27][41]. |
| **Huawei** | AI 학습용 공개 웹 데이터 수집 시 `robots.txt` 준수·개인정보 탐지·제거 및 관할권별 거부권 명시 [24]. 미성년자용 생성형 AI 기능 보호 사양은 `정보 미확인 (사유: 1차 출처 미확보)`. |
| **Samsung *(공개)*** | Galaxy AI 미성년자 계정별 차단·연령 제한 세부 공개 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |

### 축 8. 지역별 차등 적용
> **규제 요약**: 법정 디지털 동의 연령(KR 14세, US 13/18세, BR 16/18세 등)과 앱스토어·AI 규제가 관할권마다 다르므로 동적 지역 분기가 필수다 [4][10][19][21].

| 회사 | 최신 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Gemini 감독 계정 EEA·스위스·UK 미제공 [21]; Play Age Signals API 브라질 선출시→호주·캐나다→글로벌 확대 [7]; Ask Family Link 미국 영어 선출시 [8]; Galaxy Watch for Kids 미국 한정 [6]; Play Families 지역 제한 배포 허용 [13]. |
| **Apple** | `AgeRangeService.requiredRegulatoryFeatures`(iOS 26.4+)로 위치·계정 기반 법정 요건 자동 판별 [4]. TX(시행)·CA(2027-01-01)·BR(iOS 27.1+)·ID/UAE(예정)·AL(보류)·EU(대체 스토어·Siri AI 초기 미제공·미등급 차단)·KR(Ask to Buy 후 연령 확인, Apple Watch For Your Kids 미지원) 초정밀 분기 [4][14][26][31][40]. |
| **Xiaomi** | 국가별 커머스 사이트(KR·UK·MX·SG·AE) 운영; 보호자 통제 관할권별 차등 적용 문서는 `정보 미확인 (사유: 글로벌 문서만 존재)` [15]. |
| **Huawei** | 국가별 사이트(SG·AE·LATAM·UK) 운영; `WATCH KIDS 4 Pro`는 EU GDPR 3중 보안 준수를 명시 [25]. 관할권별 OS 규제 차등 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |
| **Samsung *(공개)*** | `Galaxy Watch for Kids` 미국 한정(한국 미지원) [6][33]. 관할권별 자녀 계정 규제 분기 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |

### 축 9. 규제기관 협력·컴플라이언스 조직
> **규제 요약**: EU DSA 위험평가·조정자 협력, 브라질 ANPD 모니터링(37개사)·반기 보고, 한국 PIPC·영국 Ofcom 코드 준수가 상시 컴플라이언스 체계를 요구한다 [1][10][11][12][42].

| 회사 | 최신 대응 현황 (공개 1차 출처 기준) |
|---|---|
| **Google** | Safety Center·Play Console 정책 센터로 COPPA·GDPR 준수 프레임워크 공개, 교사 승인(`Teacher Approved`) 외부 전문가 협업 운영 [13][43]. |
| **Apple** | `Expert Endorsed`(임상·아동발달 연구 기반 가이드) 반영, Developer Support 연령 보증 전용 허브 및 Sandbox 테스트 환경 제공 [4][28]. |
| **Xiaomi** | `Xiaomi Trust Center` 운영 및 키즈 워치 TÜV SÜD 방수 테스트 보고서 공개 [23][44]. 아동 안전 전담 조직 규모는 `정보 미확인 (사유: 1차 출처 미확보)`. |
| **Huawei** | `Huawei Trust Center` 운영 및 `WATCH KIDS 4 Pro`의 TÜV Rheinland 웨어러블 안전 인증·US FDA 실리콘 기준 준수 공개 [25][45]. |
| **Samsung *(공개)*** | 아동·미성년자 규제 전담 컴플라이언스 조직 공개 문서는 `정보 미확인 (사유: 1차 출처 미확보)`. |

---

## 2. 회사별 규제 대응 총괄

| 회사 | 강점 축 | 상대적 공백·확인 한계 |
|---|---|---|
| **Apple** | 축 1(연령 보증 API), 축 2(재동의·철회), 축 5(iOS 27 Screen Time), 축 7(Siri/AI 통제), 축 8(초정밀 지역 분기) [4][26] | 한국 등 일부 국가에서 `Apple Watch For Your Kids` 미지원 [31]; Apple 생태계 종속 |
| **Google** | 축 1(`Play Age Signals API`), 축 3·4(Play Families 식별자·맞춤광고 차단), 축 5(`Ask Family Link` AI 제어), 축 7(Gemini 필터) [7][8][13][21] | iOS 자녀 기기 감독 불가 [20]; EEA·UK 감독 계정 Gemini 미제공 [21] |
| **Xiaomi** | Android/Family Link 기본 연동 + 글로벌 `Smart Kids Watch` 폐쇄형 OS·AES-256·iOS 호환 [15][23] | 자체 OS 연령 보증 API·AI 미성년자 보호·지역별 차등 규제 문서 부재 [15][41] |
| **Huawei** | 글로벌 `WATCH KIDS 4 Pro`의 EU GDPR 3중 보안·TÜV 인증·일광 측정 + AI 학습 개인정보 제거·거부권 명시 [24][25] | GMS/Family Link 부재 환경에서의 스마트폰 `Digital Balance`·AppGallery 연령 기준 원문 접근성 저하(JS 셸) |
| **Samsung *(공개)*** | Samsung Account 가족 그룹·One UI 9.0 전체 앱 허용 제어·US `Galaxy Watch for Kids` [5][33] | 자체 OS/Galaxy Store 연령 신호 API, 13~17세 자동 기본 보호, Galaxy AI 미성년자 통제, 비삼성 보호자 원격 제어, `Galaxy Watch for Kids` 한국 미지원 [5][6] |

---

## 3. 규제 → 대응 역인덱스

| 규제·집행 (관할권) | 핵심 법적 의무·제재 | 경쟁사 확인 대응 |
|---|---|---|
| **EU DSA 제28조 가이드라인 & TikTok 19.1억 유로 과징금** (EU, 2025-07-14 / 2026-12-17) [1][2][11] | 기본 비공개·무한 스크롤/야간 이용 등 중독적 설계 차단·AI 챗봇 안전장치·연령 보증 블루프린트 | **Google**: EEA/UK 감독 계정 Gemini 미제공 + 추가 필터 [21] / **Apple**: EU Siri AI 초기 미제공·미등급 앱 차단·대체 스토어 통제 [26][40] |
| **미국 주별 앱스토어 연령 보증법 & 텍사스 Roblox 7,500만 달러 합의** (US TX 2026-06-04·12-23, CA 2027-01-01) [3][4] | 18세 미만 연령 확인, 가족 연결, OS 연령 범주 API, 중대 변경 재동의, 동의 철회, 13세 미만 기본 화면 시간 | **Apple**: `Declared Age Range API` + `PermissionKit(Significant Change)` + `RESCIND_CONSENT` [4] / **Google**: `Play Age Signals API` 글로벌 확대 [7] |
| **미국 연방 COPPA 개정 및 FTC 집행** (16 CFR Part 312, 2025-06-23 발효 / 2026-02-25 연령 확인 성명 / 2026-12-22 Roblox 연방 제소·4개사 경고장) [17][18][48][49] | 검증 가능한 보호자 동의, 아동 식별자·제3자 공유 통제, 연령 확인 기술 장려, 아동 성착취·안전 기만·COPPA 위반 집행 | **Google**: Play Families 정책(AAID 등 식별자 차단·인증 SDK·중립 연령 화면) [13] / **Samsung**: 13세 미만 신용카드 CVV 확인 [5] |
| **브라질 ECA Digital & ANPD 연령 확인 가이드** (BR, 2026-03-17 발효 / 적응 기한 연장) [9][10] | OS·앱스토어 연령 신호 API(제12조), 자기신고 금지, 16세 이하 보호자 연결, 루트박스·맞춤광고 금지 | **Google**: 브라질 최초 `Play Age Signals API` 배포 [7] / **Apple**: 브라질 `Declared Age Range API`(iOS 27.1+) 지원 [4] |
| **영국 Online Safety Act** (UK, 아동 보호 의무 발효) [12] | 18세 미만 유해 콘텐츠 차단용 신뢰형 연령 확인, 낯선 성인 DM 차단, VPN 우회 조장 금지 | **Apple**: `Communication Safety`(노출·잔혹·폭력) + `Allowed Contacts`(신규 연락처 승인 필수) [26][28] / **Google**: UK 감독 계정 Gemini 미제공 [21] |
| **한국 개인정보보호법(만 14세 미만) & PIPC 안내서·GRAC** (KR) [14][19][36][42][46] | 만 14세 미만 법정대리인 동의·직접 권리행사, 아동·청소년 개인정보 보호 안내서, 게임 연령 등급 | **Apple**: 한국 Ask to Buy 승인 후 별도 연령 확인 분기 [14] / **Google**: 한국어 Family Link 및 IARC/GRAC 연동 등급 체계 [37] |
| **싱가포르 IMDA 앱 유통 실행규범 & 인도네시아·UAE 신규 요건** (SEA·MENA) [4][34] | 지정 앱스토어 연령 보증·유해 앱 차단, ID·UAE 신규 계정 연령 보증 | **Apple**: 인도네시아·UAE 신규 Apple 계정 연령 보증 요건 대응 예고 [4] / **Google**: `Play Age Signals API` 글로벌 확대 [7] |

2026년 12월 EU의 TikTok 19.1억 유로 제재와 텍사스의 Roblox 7,500만 달러 합의로 "중독적 설계 차단·기본 화면 시간·연령 보증"이 선언적 가이드라인에서 실질적 대규모 제재 단계로 넘어갔다. 삼성 MX사업부는 이 역인덱스를 기준으로 2027년 1분기 내 ① 미국 CA/TX·브라질·인도네시아·UAE용 연령 보증 아키텍처 ② 13~17세 기본 보호 활성화 ③ 한국 만 14세 미만 권리행사(인앱 자녀 계정 삭제) 개선을 우선 검토해야 한다.

---

## 4. 정보 미확인 항목

- **Xiaomi·Huawei·Samsung의 자체 OS 연령 신호 API 및 Galaxy AI/HyperOS AI 미성년자 통제 사양**: 정보 미확인 (사유: 1차 출처 미확보)
- **Huawei AppGallery 연령 등급 기준(`doc/app/50125`) 및 UK Digital Balance 본문**: 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: SPA JS 셸)
- **Samsung 개인정보처리방침(`privacy.samsung.com`) 내 미성년자 광고 프로파일링 세부 조항 및 한국 고객지원(`samsungsvc.co.kr`)**: 정보 미확인 (사유: 소스 도달 실패 — SPA 미추출 / HTTP 502)
- **인도네시아·UAE의 2027년 적용 예정 연령 보증 세부 법령 원문**: 정보 미확인 (사유: 1차 출처 미확보; Apple 개발자 공지에서 곧 적용 예정임만 확인)

---

## 5. 출처 목록

### Sources

[1] https://digital-strategy.ec.europa.eu/en/news/commission-fines-tiktok-eur191-billion-breaching-digital-services-act — Commission fines TikTok €1.91 billion for breaching the Digital Services Act (European Commission) | 발행일: 2026-12-17 | 원문 열람
[2] https://www.theguardian.com/technology/2026/dec/17/tiktok-record-eu-fine-impact-app-social-media-european-commission — TikTok hit with record €1.9bn EU fine (The Guardian, 교차 확인) | 발행일: 2026-12-17 | 원문 열람
[3] https://www.texasattorneygeneral.gov/news/releases/attorney-general-paxton-secures-75-million-settlement-roblox-protect-children-online-exploitation — Attorney General Paxton Secures $75 Million Settlement with Roblox (Texas OAG) | 발행일: 2026-12-23 | 원문 열람
[4] https://developer.apple.com/support/age-assurance/ — Age assurance frameworks and updates (Apple Developer Support) | 발행일: 게시일 미표기 | 원문 열람
[5] https://www.samsung.com/us/support/answer/ANS10002400/ — Manage Family groups and parental controls with your Samsung Account (Samsung US Support) | 발행일: 2026-12-07 | 원문 열람
[6] https://support.google.com/families/answer/15843593?hl=en — Set up Galaxy Watch for Kids (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[7] https://developer.android.com/blog/posts/delivering-safer-age-appropriate-experiences-on-google-play?hl=ko&auto_signin=false — Google Play에서 더 안전하고 연령에 적합한 환경 제공 (Android Developers' Blog) | 발행일: 게시일 미표기 | 원문 열람
[8] https://blog.google/innovation-and-ai/technology/families/ask-family-link-parental-controls/ — Ask Family Link: Manage parental controls just by asking (Google Blog) | 발행일: 2026-12-01 | 원문 열람
[9] https://www.gov.br/anpd/pt-br — Agência Nacional de Proteção de Dados (ANPD) | 발행일: 게시일 미표기 | 원문 열람
[10] https://www.inplp.com/publications/brazil-s-eca-digital-is-child-safety-now-a-product-requirement — Brazil's ECA Digital: Is Child Safety Now a Product Requirement? (INPLP) | 발행일: 2026-10-08 | 원문 열람
[11] https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-protection-minors — Commission publishes guidelines on the protection of minors (DSA) | 발행일: 2025-07-14 | 원문 열람
[12] https://www.gov.uk/government/news/keeping-children-safe-online-changes-to-the-online-safety-act-explained — Keeping children safe online: changes to the Online Safety Act explained (GOV.UK) | 발행일: 게시일 미표기 | 원문 열람
[13] https://support.google.com/googleplay/android-developer/answer/9893335 — Google Play Families Policies (Play Console Help) | 발행일: 게시일 미표기 | 원문 열람
[14] https://support.apple.com/en-us/105055 — Approve what your child can purchase and download with Ask to Buy (Apple Support) | 발행일: 2026-09-14 | 원문 열람
[15] https://www.mi.com/au/support/guidance/parental_control/ — How to set up and use parental controls on Xiaomi products (Xiaomi Support) | 발행일: 게시일 미표기 | 원문 열람
[16] https://developer.huawei.com/consumer/en/appgallery/ — AppGallery (HUAWEI Developers) | 발행일: 게시일 미표기 | 원문 열람
[17] https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule — Federal Register:: Children's Online Privacy Protection Rule (90 FR 16918) | 발행일: 2025-04-22 | 원문 열람
[18] https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312 — eCFR 16 CFR Part 312 (COPPA Rule) | 발행일: 게시일 미표기 | 원문 열람
[19] https://edu.moleg.go.kr/html.do?menu_code=0733 — 법제처 개인정보 처리방침(만 14세 미만 아동 처리·권리행사 기준) | 발행일: 2025-07-07 | 원문 열람
[20] https://support.google.com/families/answer/7101025 — Get started with Family Link (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[21] https://support.google.com/families/answer/16109150?hl=en — Guide your child's Gemini Apps experience (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[22] https://support.apple.com/en-us/102617 — Create an Apple Account for your child or teen (Apple Support) | 발행일: 2026-12-14 | 원문 열람
[23] https://www.mi.com/global/product/xiaomi-smart-kids-watch/ — Xiaomi Smart Kids Watch (Xiaomi Global) | 발행일: 게시일 미표기 | 원문 열람
[24] https://consumer.huawei.com/en/privacy/privacy-statement-huawei/ — Privacy Statement (HUAWEI Global) | 발행일: 게시일 미표기 | 원문 열람
[25] https://consumer.huawei.com/en/wearables/k4-pro/ — HUAWEI WATCH KIDS 4 Pro (HUAWEI Global) | 발행일: 게시일 미표기 | 원문 열람
[26] https://support.apple.com/en-us/105121 — Set up parental controls to manage your child's iPhone or iPad (Apple Support) | 발행일: 게시일 미표기 | 원문 열람
[27] https://privacy.mi.com/all/en_US/ — Privacy at Xiaomi (Global) | 발행일: 게시일 미표기 | 원문 열람
[28] https://www.apple.com/child-safety/ — Child Safety (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[29] https://developer.apple.com/app-store/review/guidelines/ — App Review Guidelines (Apple Developer) | 발행일: 게시일 미표기 | 원문 열람
[30] https://www.apple.com/apple-one/ — Apple One (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[31] https://support.apple.com/en-us/109036 — Set up Apple Watch for a family member (Apple Support) | 발행일: 2026-10-27 | 원문 열람
[32] https://consumer.huawei.com/uk/support/article/en-gb15834823/ — Set a healthy screen-time balance for your children with Digital Balance (HUAWEI Support UK) | 발행일: 게시일 미표기 | 원문 일부만 열람
[33] https://news.samsung.com/us/how-to-use-new-samsung-galaxy-watch-experience-for-kids-unpacked2025/ — How to Use the New Galaxy Watch Experience for Kids (Samsung US Newsroom) | 발행일: 2025-01-22 | 원문 열람
[34] https://www.imda.gov.sg/resources/press-releases-factsheets-and-speeches/press-releases/2025/online-safety-code-of-practice-for-app-distribution-services — New Online Safety Code of Practice for App Distribution Services (IMDA) | 발행일: 2025-01-15 | 원문 일부만 열람
[35] https://www.gov.br/mj/pt-br/assuntos/seus-direitos/classificacao-1 — Classificação Indicativa (MJSP Brazil) | 발행일: 게시일 미표기 | 원문 열람
[36] https://www.grac.or.kr/ — 게임물관리위원회 공식 누리집 | 발행일: 게시일 미표기 | 원문 열람
[37] https://support.google.com/googleplay/answer/6209544 — Apps & Games content ratings on Google Play (Google Play Help) | 발행일: 게시일 미표기 | 원문 열람
[38] https://developer.samsung.com/galaxy-store — Galaxy Store (Samsung Developers) | 발행일: 게시일 미표기 | 원문 열람
[39] https://blog.google/products-and-platforms/products/google-one/google-ai-subscriptions/ — Google AI subscription updates from Google I/O 2026 (Google Blog) | 발행일: 2026-05-19 | 원문 열람
[40] https://www.apple.com/us-edu/store — Education Pricing and Student Discounts (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[41] https://www.mi.com/global/hyperos/ — HyperOS 4 (Xiaomi Global) | 발행일: 게시일 미표기 | 원문 열람
[42] https://pipc.go.kr/np/ — 개인정보보호위원회 공식 누리집 | 발행일: 게시일 미표기 | 원문 열람
[43] https://safety.google/settings/parental-controls/ — Google's Parental Controls and Family Link (Safety Center) | 발행일: 게시일 미표기 | 원문 열람
[44] https://trust.mi.com/ — Xiaomi Trust Center | 발행일: 게시일 미표기 | 원문 열람
[45] https://www.huawei.com/en/trust-center — Trust Center (Huawei) | 발행일: 게시일 미표기 | 원문 열람
[46] https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS217&mCode=G010030000&nttId=10896 — 아동·청소년 개인정보 보호 안내서(2024.12.) (개인정보보호위원회) | 발행일: 2024-12 | 원문 일부만 열람
[47] https://developer.huawei.com/consumer/en/doc/app/50125 — Application Age Rating Standard - AppGallery Policy Center (HUAWEI Developers) | 발행일: 2026-10-08 | 원문 열람
[48] https://www.ftc.gov/news-events/news/press-releases — Press Releases (Federal Trade Commission: Roblox 연방 제소 · COPPA 4개사 경고장) | 발행일: 2026-12-22 | 원문 열람
[49] https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa — Children's Online Privacy Protection Rule ("COPPA") (Federal Trade Commission) | 발행일: 2026-02-25 | 원문 열람

---

## 문서 정보

> **문서 성격**: 매 정기 실행(`Daily` 뉴스룸 / `Weekly` 전체)마다 규제·정책 관련 검증된 변경분을 자동 백업(`live/history/`) 후 병합해 **항상 최신 9개 축 대응 현황과 규제 → 대응 역인덱스**를 유지하는 상시 최신 문서다. (`2026-12-25` 초기 기준선은 `live/history/2026-12-25-regulatory-matrix-baseline.md`에 보존)

- **파이프라인**: `mx-family-experience`
- **최종 갱신 시각 (UTC / KST)**: `2026-12-25T04:38:43Z` / `2026-12-25 13:38 KST`
- **최신 반영 변경 로그**: `changelog/2026-12-25-initial.md` *(전체 변경 이력: `changelog/CHANGELOG.md`)*
- **대상 조직 / 독자**: 삼성전자 MX사업부 서비스 경험기획 (아동·미성년자·가족 경험 담당)
- **관할권 범위**: 주력(`KR, US, EU, UK, LATAM`) / 보조(`SEA, MENA`) / 글로벌(`GLOBAL`) / 제외(`CN` — 본문 인용 완전 금지)
- **사실·의견 구분**: 경쟁사·규제 현황 및 자사 기능은 공개 1차 출처 기반 사실이며, 포지션 평가·시사점·스코어카드·추진 과제는 공개 자료 기반 기획 의견이다.
