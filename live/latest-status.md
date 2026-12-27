# Executive Summary

> **핵심 진단**: 당사(Samsung)는 `Samsung Account` 가족 그룹·One UI 9.0+ `Allowed apps`·미국 한정 `Galaxy Watch for Kids` 등 기본 아동 보호 기능을 운영하고 있으나 [7][9][24], **글로벌 OS·앱스토어 연령 보증 API, 13~17세 기본 보호, Galaxy AI 미성년자 제어, 비삼성 보호자 원격 승인, 한국(KR) 키즈 워치** 등 핵심 규제·아동보호 영역 전반에서 Apple·Google 대비 격차가 벌어져 있으며 Huawei·Xiaomi의 독립 키즈 워치 공세도 본격화되고 있다 [3][4][5][6][7][8][9][10][11][24].

---

## 1. 경쟁사 대비 당사(Samsung) 현황

| 핵심 영역 | 선도 경쟁사 (Apple · Google) | 중국 경쟁사 (Xiaomi · Huawei) | 당사 현황 *(Samsung 공개 문서 기준)* | 경쟁 포지션 |
|---|---|---|---|---|
| **규제·연령 보증 API** | Apple `Declared Age Range API`·`PermissionKit`(TX·CA·BR 배포, ID·AE 예고) [3] / Google `Play Age Signals API`(BR→글로벌) [6] | Xiaomi Google Family Link 의존 [22] / Huawei AppGallery 브라질 전용 `AL~A18`(루트박스 18+)·글로벌 `3+~18+` 연령 등급 운영 [35][41] | 미국 13세 미만 CVV 본인확인·PIN 적용 [24]. **자체 OS·Galaxy Store 연령 신호 API·재동의 규격은 정보 미확인** [24][33] | **열위 (긴급 보완)** |
| **자녀·청소년 계정 및 보호자 통제 UX** | Apple 18세 미만 법정 가족 공유 + iOS 27 `Screen Time` [3][4] / Google iOS·Android·웹 전 플랫폼 + AI 대화형 `Ask Family Link` [5][26] | Xiaomi `Digital Health`→Family Link 연동 [22] / Huawei UK `Digital Balance` 존재 확인 [30] | One UI 9.0+ `Allowed apps` 제공 [24]. 단 **13~17세 보호자 통제 기본 OFF**, **비삼성 보호자 원격 승인 불가**, 자녀 계정 삭제 시 웹 이탈 [24] | **열위 (구조 개선)** |
| **AI 미성년자 보호** | Apple Siri·Apple Intelligence 항목별 차단 [4] / Google Gemini 부모 옵트인·EEA/UK 미제공·`Ask Family Link` 미학습 [5][31] | Huawei AI 학습 개인정보 제거·거부권 명시 [28] / Xiaomi 미확인 | Galaxy AI 미성년자 보호 정책·보호자 제어 토글 **공개 문서 정보 미확인** | **공백 (명문화 필요)** |
| **키즈 워치 (아동 보호)** | Apple `Apple Watch For Your Kids`(LTE, Schooltime·일광시간, **한국 미지원**) [8] / Google 삼성과 협업·Fitbit [7][9] | Huawei `WATCH KIDS 4 Pro`(EU GDPR 3중 보안·9중 측위·일광 측정) [10] / Xiaomi `Smart Kids Watch`(**iOS 호환**·AES-256) [11] | **`Galaxy Watch for Kids`(Watch7 LTE)는 미국 한정(한국 미지원)** [7][9] | **기회 (한국 선점 가능)** |

---

## 2. 핵심 이슈

1. **[규제·과징금 리스크] 글로벌 법정 연령 보증 및 대규모 집행 본격화**
   - EU 집행위가 TikTok에 중독적 설계로 **19.1억 유로** 과징금을 부과했고(2026-12-17) [1], 텍사스 법무부는 Roblox와 **7,500만 달러** 합의(연령 보증·13세 미만 기본 화면 시간 의무, 12-23)를 발표했다 [2]. 브라질 ECA Digital은 2027년 초 본격 제재(매출 최대 10%)를 예고했고 [20][21], 미국 캘리포니아는 **2027년 1월 1일**부터 18세 미만 연령 확인·OS 연령 범주 자동 공유를 시행한다 [3].
   - Apple·Google이 OS/앱스토어 연령 API를 선제 배포해 규제 기준선을 끌어올린 만큼 [3][6], Galaxy Store·Samsung Account의 대응 일정과 기술 규격 공백은 단기 최우선 컴플라이언스 리스크다.

2. **[청소년·AI 보호 공백] 13~17세 기본 OFF 및 Galaxy AI 가드레일 부재**
   - 텍사스·캘리포니아·영국 OSA·브라질(16세 이하) 규제는 모두 13세 이상 청소년 보호를 핵심 요건으로 삼고 있다 [3][19][21]. 반면 삼성은 13~17세 초대 가입 시 **보호자 통제가 기본 OFF**이며 [24], 경쟁사들이 이미 배포한 생성형 AI 연령 차단·미학습 정책도 공개 문서상 확인되지 않는다 [4][5][31].

3. **[보호자 제어 UX 마찰] 비삼성 보호자 배제 및 사후 관리 단절**
   - Google `Family Link`는 iOS·Android·웹 전 플랫폼과 자연어 제어 `Ask Family Link`를 제공하고 [5][26], Xiaomi 키즈 워치 앱도 iOS를 지원한다 [11]. 반면 삼성은 **비삼성 폰 보호자의 원격 승인이 불가능**하고, 자녀 계정 삭제 시 모바일에서 웹(`account.samsung.com`)으로 이탈해 자녀 계정으로 직접 로그인해야 한다 [24].
   - 보호자 중 한 명만 타사 폰을 사용해도 아동 보호 승인·관리 플로우가 끊기는 구조는 실제 가정 내 보호 기능 채택을 가로막는다.

4. **[아동 전용 기기 공백] 한국(KR) 키즈 워치 미지원 및 중화권 공세**
   - `Galaxy Watch for Kids`와 `Apple Watch For Your Kids` 모두 **현재 한국(KR) 미지원**인 사이 [7][8][9], Huawei(`WATCH KIDS 4 Pro`·EU GDPR 3중 보안·일광 측정)와 Xiaomi(`Smart Kids Watch`·iOS 호환·가족 채팅)는 독립 앱 기반 키즈 워치로 글로벌 아동 안전 기기 시장을 공략하고 있다 [10][11].

---

## 3. 향후 추진 과제

> 공개 1차 출처 기반 진단이므로, 착수 전 법무·개발팀의 사내 비공개 로드맵과 대조해 중복·일정을 확정한다. *(상세 갭 체크리스트: `live/service-benchmark.md` 9장)*

| 우선순위 | 추진 과제 | 해결 대상 이슈 | 목표·성공 기준 | 주요 유관 조직 *(제안)* |
|---|---|---|---|---|
| **P0 (즉시)** | **OS·Galaxy Store 연령 보증 API 및 재동의·철회 규격 구축** | US(CA 2027-01-01·TX)·BR·SG·ID·AE 연령 보증 의무 [3][6][21][23] | Apple `Declared Age Range API`·Google `Play Age Signals API` 수준의 연령 범주 신호 및 중대 변경 재동의·즉시 철회 지원 | Samsung Account · Galaxy Store · 법무 |
| **P0 (즉시)** | **13~17세 청소년 보호 기본값(Default-ON) 자동화** | 13~17세 기본 OFF로 인한 글로벌 청소년 규제 미충족 [3][12][19][21][24] | 관할권별 법정 연령(KR 14세·US/UK/BR 16~18세)에 맞춰 가족 그룹 가입 즉시 기본 보호 자동 적용 | One UI · Samsung Account · 서비스 기획 |
| **P0 (즉시)** | **Galaxy AI 미성년자 보호 정책·제어 토글 공개** | EU DSA·UK OSA AI 안전 요건 및 경쟁사 대비 AI 제어 공백 [4][5][17][31] | 연령별 Galaxy AI 기능 차단·부모 옵트인 토글 제공 및 자녀 데이터 AI 학습 미사용 명문화 | Galaxy AI · 프라이버시 · 서비스 기획 |
| **P1 (중기)** | **한국(KR) `Galaxy Watch for Kids` 출시 및 설정 단순화** | Apple·삼성 모두 공백인 한국 키즈 워치 시장 선점 및 중화권 방어 [7][8][9][10][11] | 국내 통신 3사 LTE 키즈 요금제 연동 출시 및 Samsung/Google 이중 계정 온보딩 마찰 축소 | 웨어러블 · 한국총괄 · 서비스 기획 |
| **P1 (중기)** | **비삼성 보호자 원격 승인 채널 & 부모 인앱 사후 관리 완결** | 비삼성 보호자 배제 및 자녀 계정 삭제 웹 이탈 마찰 [5][11][24] | 웹 포털/크로스 플랫폼 원격 승인 지원 + 부모 기기 `Family` 설정 내 자녀 계정 삭제·암호 리셋 완결 | Samsung Account · 웹/클라우드 · UX |

---

## 4. 최신 규제별 현황 및 회사별 대응 매트릭스

> **범위**: 법안이 **공개 예정**, **공개 후 시행 전**, 또는 **최근 시행·집행 중**인 규제를 **규제별 1행**으로 분리해 정리한다. 대응이 공개 1차 출처로 확인되지 않은 셀은 `정보 미확인`으로 표기한다.

| 권역 | 법안·규제명 | 단계 · 일정 | 핵심 요구사항 · 최근 집행 · 벌금 | Apple | Google | Xiaomi | Huawei | Samsung *(공개)* | 출처 |
|---|---|---|---|---|---|---|---|---|---|
| **KR** | 개인정보보호법 아동·청소년 보호 (만 14세 미만 · PIPC 안내서) | 최근 시행·개정 (안내서 2024.12 / 방침 2025.07 / 2026 중점 과제) | 만 14세 미만 수집 시 법정대리인 동의 필수(문자 등 확인), 14세 미만 열람·삭제 대리인 직접 행사(14세 이상 본인/대리인). PIPC 안전조치 위반 과징금 집행 지속(예: 델인터내셔널 6억 3,400만 원; 아동 특화 개별 과징금 원문 정보 미확인) | 한국 Ask to Buy 승인 후 별도 연령 확인 분기 적용 | 한국어 Family Link·Google Play 연령 등급 운영 | 정보 미확인 | 정보 미확인 | 정보 미확인 | [12][13][14][15][34][37] |
| **US (연방)** | 연방 COPPA 최종 개정 규칙 (16 CFR Part 312) | 최근 시행 · 최근 집행 (2025-06-23 발효 / 2026-12-22 연방 제소) | 13세 미만 검증 가능한 보호자 동의·아동 식별자/제3자 공유 통제·보유 및 삭제 의무 강화. **2026-02-25 FTC 연령 확인 기술 장려 정책 성명**, **2026-12-22 FTC·펜실베이니아·유타 주 Roblox 및 CEO 연방 제소(아동 성착취 노출·안전기능 기만·COPPA 위반)** 및 아동 대상 앱·웹 운영사 **4곳 COPPA 경고장 발송** | 13세 미만 Child Account 성인 확인·Family Sharing 필수 | Play Families 정책(맞춤광고·AAID/IMEI 등 식별자 차단·중립 연령 화면) | Google Family Link 연동 | 정보 미확인 | 미국 13세 미만 가족 그룹·신용카드 CVV 본인확인·보호자 PIN 필수 | [16][22][24][25][32][39][40] |
| **US (TX)** | 텍사스 주 앱스토어·미성년자 연령 보증 및 아동 안전 집행 | 최근 시행 · 최근 집행 (2026-06-04 시행 / 2026-12-23 합의) | 18세 미만 신규 계정 가족 공유·연령 확인·중대 변경 재동의·동의 철회 의무. 텍사스 법무부 Roblox **7,500만 달러** 합의(2026-12-23: 연령 보증·성인-아동 대화 제한·13세 미만 기본 화면 시간·제3자 감사) | 2026-06-04 시행 완료 — 18세 미만 가족 공유 의무, `Declared Age Range API` 자동 공유, `PermissionKit` 재동의·`RESCIND_CONSENT` 철회 | `Play Age Signals API` 확대·Family Link 중앙 관리 | 정보 미확인 | 정보 미확인 | One UI 9.0+ `Allowed apps`·US `Galaxy Watch for Kids` 제공; 13~17세 기본 OFF·자체 연령 API 정보 미확인 | [2][3][6][7][24] |
| **US (CA)** | 캘리포니아 주 18세 미만 연령 확인·연령 범주 공유 요건 | **시행 전** (`2027-01-01` 시행 임박) | 2027-01-01 이후 신규 18세 미만 계정의 보호자 연령 확인 및 개발자 요청 시 연령 범주 자동 공유 의무. *(시행 전으로 집행·벌금 사례 없음)* | 2027-01-01 적용 확정 — 18세 미만 보호자 연령 확인·`Declared Age Range API` 자동 공유(iOS/iPadOS/macOS 27.3+) | `Play Age Signals API` 글로벌 확대 추진 | 정보 미확인 | 정보 미확인 | 정보 미확인 | [3][6] |
| **US (AL·UT·LA)** | 앨라배마 HB161 및 유타·루이지애나 연령 보증 법안 | **시행 전** (AL 2027-01-01 예정이나 규칙 제정 대기로 보류 / UT·LA 예정) | 주 단위 앱스토어·계정 연령 확인 및 중대 변경 재동의 추진. *(세부 규칙 제정 대기로 집행·벌금 사례 없음)* | AL HB161은 규칙 제정 대기로 배포 일시 보류, UT·LA 지원 예정 공지 | 정보 미확인 | 정보 미확인 | 정보 미확인 | 정보 미확인 | [3] |
| **EU** | DSA 제28조 미성년자 보호 가이드라인 및 중독적 설계 집행 | 최근 시행 · 대규모 집행 (가이드라인 2025-07-14 / 제재 2026-12-17) | 기본 비공개·과도한 사용 유도(무한 스크롤·스트릭·자동재생·야간 이용) 차단·AI 챗봇 안전장치·연령 확인 블루프린트. EU 집행위 TikTok에 DSA 최대 **19.1억 유로** 과징금 부과(2027-05 말 이행계획 제출 명령) | EU `Siri AI` 초기 미제공, EU 미등급(Unrated) 앱 차단·대체 앱 유통 설치 제어 제공 | **EEA 감독 계정 Gemini 앱 미제공**, Play Families GDPR 준수·맞춤광고 차단 | 정보 미확인 | `WATCH KIDS 4 Pro` **EU GDPR 3중 보안** 및 AI 학습 개인정보 제거·거부권 명시 | 정보 미확인 | [1][4][10][17][18][28][31][32] |
| **EU** | EU KIDS Act 입법 제안 | **공개 예정 · 입법 추진** (2026-12-17 집행위 공지 언급) | EU 집행위가 TikTok 제재 보도자료에서 `EU KIDS Act proposal`('EU Keeping Internet Digital Spaces Accountable and Trustworthy') 추진을 명시. *(세부 조문·벌금 공개 전)* | 정보 미확인 | 정보 미확인 | 정보 미확인 | 정보 미확인 | 정보 미확인 | [1] |
| **UK** | 영국 온라인안전법(Online Safety Act) 아동 보호 의무 | 최근 시행 (발효 중) | 18세 미만 유해 콘텐츠 차단용 신뢰형 연령 확인(일일 500만 건 추가 확인), 낯선 성인 DM 차단, VPN 우회 조장 금지. 위반 시 글로벌 매출 최대 **10% 또는 1,800만 파운드** 벌금 가능 | `Communication Safety`(노출·잔혹·폭력) + `Allowed Contacts`(신규 연락처 승인) + 18세 미만 `Limit Adult Websites` 기본 ON | **UK 감독 계정 Gemini 앱 미제공**, SafeSearch·Play 등급 통제 | Google Family Link 연동 | UK 공식 지원 포털에 `Digital Balance` 제공 확인(세부 본문 정보 미확인) | 정보 미확인 | [4][19][22][26][29][30][31] |
| **LATAM (BR)** | 브라질 ECA Digital (법률 제15,211/2025호) 및 ANPD 연령 확인 가이드 | 최근 시행 · 적응 기한 연장 (2026-03-17 발효 / 2027 초 본격 제재 예고) | **OS·앱스토어 연령 신호 API(제12조)**, 자기신고 금지, 16세 이하 보호자 연결, 루트박스·맞춤광고 금지, 포르투갈어 반기 보고. ANPD 37개사 모니터링·Discord 라이브 예방 중단, 위반 시 브라질 매출 최대 **10%(또는 최대 5,000만 헤알)** 과징금 | 브라질 `Declared Age Range API`(iOS/iPadOS 27.1+) 동의 기반 연령 범주·확인 방식 신호 지원 | **브라질 최초 `Play Age Signals API` 배포** (Family Link 중앙 관리) | 정보 미확인 | AppGallery **브라질 전용 7단계 연령 등급(`AL~A18`, 도박·루트박스 `A18` 제한)** 및 포르투갈어 기준 운영(2026-10-08 갱신) | 정보 미확인 | [3][6][20][21][41] |
| **SEA (SG)** | 싱가포르 IMDA 앱 유통 서비스 온라인 안전 실행규범 | 최근 시행 (2025-01-15 발표 / 2025-06-10 갱신) | 지정 앱스토어의 이용자 보호·미성년자 유해 앱 차단 및 연령 보증 의무. *(개별 벌금 집행 원문 정보 미확인)* | App Store 연령 등급·`Ask to Buy` 운영 | `Play Age Signals API` 글로벌 확대·Play 등급·승인 운영 | 정보 미확인 | AppGallery 글로벌 5단계 연령 등급(`3+/7+/12+/16+/18+`) 심사 기준 운영 | Galaxy Store 개발자 포털 운영(싱가포르 IMDA 세부 대응 정보 미확인) | [4][6][14][23][26][33][35][41] |
| **SEA (ID)** | 인도네시아 신규 계정 연령 보증 요건 | **시행 전** (곧 적용 예정, 2026-12-25 Apple 공지) | 인도네시아 내 계정 대상 신규 연령 보증 요건 적용 예고. *(세부 법령 조문·벌금 원문 정보 미확인)* | 인도네시아 Apple 계정 신규 연령 보증 요건 곧 적용 공식 예고 | 정보 미확인 | 정보 미확인 | 정보 미확인 | 정보 미확인 | [3] |
| **MENA (AE)** | UAE 신규 계정 연령 보증 요건 및 TDRA 아동 디지털 안전 | **시행 전** (곧 적용 예정, 2026-12-25 Apple 공지) | UAE 내 계정 대상 신규 연령 보증 요건 적용 예고 및 TDRA 디지털 안전 감독. *(세부 법령·벌금 원문 정보 미확인)* | UAE Apple 계정 신규 연령 보증 요건 곧 적용 공식 예고 | 정보 미확인 | 정보 미확인 | 정보 미확인 | 정보 미확인 | [3][27] |

---

## 5. 경쟁사 4사 + 자사 아동·청소년 보호 통합 비교표

| 비교 축 | Apple | Google | Xiaomi | Huawei | Samsung *(공개 문서 기준)* |
|---|---|---|---|---|---|
| **자녀·청소년 계정** | 13세 미만 필수·최대 18세(법정 지역 가족 공유 의무) [3][25] | 13세 미만 감독 계정·기존 계정 감독 추가 (6인) [26][36] | Google 계정·Family Link 연동 [22] | 글로벌 방침 내 미성년자 처리 조항 [28] | 13세 미만 필수·13~17세 초대 가입(**보호자 통제 기본 OFF**) [24] |
| **보호자 통제·UX** | iOS 27 `Screen Time`(`Ask to Buy/Browse`, `Comm. Safety`, `Screen Distance`) [4][29] | `Family Link`(iOS/Android/웹) + **`Ask Family Link`**(AI 대화형, 2026-12-01) [5][26] | `Digital Health` → Google Family Link 연동 [22] | UK `Digital Balance` 존재 확인(본문 정보 미확인) [30] | One UI 9.0+ `Allowed apps`(2026-12-07); **비삼성 보호자 원격 승인 불가** [24] |
| **AI 미성년자 보호** | Screen Time 내 Siri·Apple Intelligence 항목별 차단; EU 초기 미제공 [4] | 13세 미만 Gemini 부모 옵트인+필터; EEA·UK 미제공; `Ask Family Link` 미학습 [5][31] | 정보 미확인 | AI 학습 개인정보 제거·거부권 명시 [28] | 정보 미확인 |
| **키즈 워치 (아동 보호)** | `Apple Watch For Your Kids`(LTE, Schooltime·일광시간) [8] | `Galaxy Watch for Kids`(삼성과 협업)·Fitbit·`Teacher Approved` [7][26][32] | **`Smart Kids Watch`**(2MP 영상·가족채팅·AES-256·**iOS 호환**) [11] | **`WATCH KIDS 4 Pro`**(5MP·9중 측위·**EU GDPR 3중 보안**·일광 측정) [10] | **`Galaxy Watch for Kids`**(Watch7 LTE, **미국 한정**) [7][9] |
| **한국(KR) 규제·보호 특이사항** | `Apple Watch For Your Kids` **한국 미지원** [8]; Ask to Buy 후 연령 확인 [14] | 한국어 Family Link·Play 등급 운영 [34][37] | `mi.com/kr` 운영; 한국 전용 키즈 서비스 정보 미확인 [38] | 한국 공식 키즈 서비스 정보 미확인 | **`Galaxy Watch for Kids` 한국 미지원** [9]; 한국 전용 14세 미만 보호 플로우 원문 정보 미확인 |

---

## 6. 출처 목록

### Sources

[1] https://digital-strategy.ec.europa.eu/en/news/commission-fines-tiktok-eur191-billion-breaching-digital-services-act — Commission fines TikTok €1.91 billion for breaching the Digital Services Act (European Commission) | 발행일: 2026-12-17 | 원문 열람
[2] https://www.texasattorneygeneral.gov/news/releases/attorney-general-paxton-secures-75-million-settlement-roblox-protect-children-online-exploitation — Attorney General Paxton Secures $75 Million Settlement with Roblox (Texas OAG) | 발행일: 2026-12-23 | 원문 열람
[3] https://developer.apple.com/support/age-assurance/ — Age assurance frameworks and updates (Apple Developer Support) | 발행일: 게시일 미표기 | 원문 열람
[4] https://support.apple.com/en-us/105121 — Set up parental controls to manage your child's iPhone or iPad (Apple Support) | 발행일: 게시일 미표기 | 원문 열람
[5] https://blog.google/innovation-and-ai/technology/families/ask-family-link-parental-controls/ — Ask Family Link: Manage parental controls just by asking (Google Blog) | 발행일: 2026-12-01 | 원문 열람
[6] https://developer.android.com/blog/posts/delivering-safer-age-appropriate-experiences-on-google-play?hl=ko&auto_signin=false — Google Play에서 더 안전하고 연령에 적합한 환경 제공 (Android Developers' Blog) | 발행일: 게시일 미표기 | 원문 열람
[7] https://news.samsung.com/us/how-to-use-new-samsung-galaxy-watch-experience-for-kids-unpacked2025/ — How to Use the New Galaxy Watch Experience for Kids (Samsung US Newsroom) | 발행일: 2025-01-22 | 원문 열람
[8] https://support.apple.com/en-us/109036 — Set up Apple Watch for a family member (Apple Support) | 발행일: 2026-10-27 | 원문 열람
[9] https://support.google.com/families/answer/15843593?hl=en — Set up Galaxy Watch for Kids (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[10] https://consumer.huawei.com/en/wearables/k4-pro/ — HUAWEI WATCH KIDS 4 Pro (HUAWEI Global) | 발행일: 게시일 미표기 | 원문 열람
[11] https://www.mi.com/global/product/xiaomi-smart-kids-watch/ — Xiaomi Smart Kids Watch (Xiaomi Global) | 발행일: 게시일 미표기 | 원문 열람
[12] https://edu.moleg.go.kr/html.do?menu_code=0733 — 법제처 개인정보 처리방침(만 14세 미만 아동 처리·권리행사 기준) | 발행일: 2025-07-07 | 원문 열람
[13] https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS217&mCode=G010030000&nttId=10896 — 아동·청소년 개인정보 보호 안내서(2024.12.) (개인정보보호위원회) | 발행일: 2024-12 | 원문 일부만 열람
[14] https://support.apple.com/en-us/105055 — Approve what your child can purchase and download with Ask to Buy (Apple Support) | 발행일: 2026-09-14 | 원문 열람
[15] https://pipc.go.kr/np/ — 개인정보보호위원회 공식 누리집 | 발행일: 게시일 미표기 | 원문 열람
[16] https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule — Federal Register:: Children's Online Privacy Protection Rule (90 FR 16918) | 발행일: 2025-04-22 | 원문 열람
[17] https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-protection-minors — Commission publishes guidelines on the protection of minors (DSA) | 발행일: 2025-07-14 | 원문 열람
[18] https://www.theguardian.com/technology/2026/dec/17/tiktok-record-eu-fine-impact-app-social-media-european-commission — TikTok hit with record €1.9bn EU fine (The Guardian, 교차 확인) | 발행일: 2026-12-17 | 원문 열람
[19] https://www.gov.uk/government/news/keeping-children-safe-online-changes-to-the-online-safety-act-explained — Keeping children safe online: changes to the Online Safety Act explained (GOV.UK) | 발행일: 게시일 미표기 | 원문 열람
[20] https://www.gov.br/anpd/pt-br — Agência Nacional de Proteção de Dados (ANPD) | 발행일: 게시일 미표기 | 원문 열람
[21] https://www.inplp.com/publications/brazil-s-eca-digital-is-child-safety-now-a-product-requirement — Brazil's ECA Digital: Is Child Safety Now a Product Requirement? (INPLP) | 발행일: 2026-10-08 | 원문 열람
[22] https://www.mi.com/au/support/guidance/parental_control/ — How to set up and use parental controls on Xiaomi products (Xiaomi Support) | 발행일: 게시일 미표기 | 원문 열람
[23] https://www.imda.gov.sg/resources/press-releases-factsheets-and-speeches/press-releases/2025/online-safety-code-of-practice-for-app-distribution-services — New Online Safety Code of Practice for App Distribution Services (IMDA) | 발행일: 2025-01-15 | 원문 일부만 열람
[24] https://www.samsung.com/us/support/answer/ANS10002400/ — Manage Family groups and parental controls with your Samsung Account (Samsung US Support) | 발행일: 2026-12-07 | 원문 열람
[25] https://support.apple.com/en-us/102617 — Create an Apple Account for your child or teen (Apple Support) | 발행일: 2026-12-14 | 원문 열람
[26] https://support.google.com/families/answer/7101025 — Get started with Family Link (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[27] https://tdra.gov.ae/en/ — Telecommunications and Digital Government Regulatory Authority (UAE TDRA) | 발행일: 게시일 미표기 | 원문 열람
[28] https://consumer.huawei.com/en/privacy/privacy-statement-huawei/ — Privacy Statement (HUAWEI Global) | 발행일: 게시일 미표기 | 원문 열람
[29] https://www.apple.com/child-safety/ — Child Safety (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[30] https://consumer.huawei.com/uk/support/article/en-gb15834823/ — Set a healthy screen-time balance for your children with Digital Balance (HUAWEI Support UK) | 발행일: 게시일 미표기 | 원문 일부만 열람
[31] https://support.google.com/families/answer/16109150?hl=en — Guide your child's Gemini Apps experience (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[32] https://support.google.com/googleplay/android-developer/answer/9893335 — Google Play Families Policies (Play Console Help) | 발행일: 게시일 미표기 | 원문 열람
[33] https://developer.samsung.com/galaxy-store — Galaxy Store (Samsung Developers) | 발행일: 게시일 미표기 | 원문 열람
[34] https://families.google/intl/ko/familylink/ — Google Family Link 한국어 공식 페이지 | 발행일: 게시일 미표기 | 원문 열람
[35] https://developer.huawei.com/consumer/en/appgallery/ — AppGallery (HUAWEI Developers) | 발행일: 게시일 미표기 | 원문 열람
[36] https://support.google.com/families/answer/7251139 — Create & manage a shared YouTube TV membership, or family group (Google Help) | 발행일: 게시일 미표기 | 원문 열람
[37] https://support.google.com/googleplay/answer/6209544 — Apps & Games content ratings on Google Play (Google Play Help) | 발행일: 게시일 미표기 | 원문 열람
[38] https://www.mi.com/kr/ — Xiaomi Korea 공식 웹사이트 | 발행일: 게시일 미표기 | 원문 열람
[39] https://www.ftc.gov/news-events/news/press-releases — Press Releases (Federal Trade Commission: Roblox 연방 제소 · COPPA 4개사 경고장) | 발행일: 2026-12-22 | 원문 열람
[40] https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa — Children's Online Privacy Protection Rule ("COPPA") (Federal Trade Commission) | 발행일: 2026-02-25 | 원문 열람
[41] https://developer.huawei.com/consumer/en/doc/app/50125 — Application Age Rating Standard - AppGallery Policy Center (HUAWEI Developers) | 발행일: 2026-10-08 | 원문 열람

---

## 문서 정보

> **역할 (전담 범위)**: 이 문서는 **규제 및 아동·청소년 보호 중심의 Executive Summary**다.
> - 상세 규제 대응 9개 축·역인덱스 → `live/regulatory-matrix.md` (`경쟁사 규제대응 현황`)
> - S1~S7 UX 흐름·키즈 워치·가족간 정보 공유·스코어카드·P0/P1 갭 체크리스트 → `live/service-benchmark.md` (`경쟁사 가족 서비스 BM`)
> - 구독 가격·교육 할인·기기 판촉·마케팅 포지셔닝 → `live/promotions-marketing.md` (`경쟁사 마케팅 BM`)
> - 날짜별 변경 이력 및 커버리지 공백 상세 → `changelog/CHANGELOG.md` · `changelog/2026-12-25-initial.md` (`변경이력`)

- **파이프라인**: `mx-family-experience`
- **최종 갱신 시각 (UTC / KST)**: `2026-12-25T04:38:43Z` / `2026-12-25 13:38 KST`
- **최신 반영 변경 로그**: `changelog/2026-12-25-initial.md` (누적 틱 `1`회)
- **감시 대상**: Apple, Google, Xiaomi, Huawei (+ 자사 비교 기준 Samsung 공개 문서) | **제외**: `CN` (중국 완전 제외)
- **사실·의견 구분**: 경쟁사·규제 현황 및 자사 기능은 공개 1차 출처 기반 사실이며, 포지션 평가·시사점·스코어카드·추진 과제는 공개 자료 기반 기획 의견이다.
