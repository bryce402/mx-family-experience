# MX Family & Minor Safety 주간 인텔리전스 다이제스트 (첫 실행 스윕)

- **파이프라인**: `mx-family-safety`
- **대상 독자**: 삼성전자 MX사업부 서비스 경험기획자
- **작성 기준 시각 (UTC / KST)**: `2026-12-25T01:51:12Z` / `2026-12-25 10:51 KST`
- **적용 워치 계약**: `watches/mx-family-safety.json`
- **적용 소스 레지스트리**: `sources/registry.yaml`

> **작성 규칙**: 모든 사실 주장에는 1차 소스 URL과 확인 시각을 병기한다. 해석 문장은 `[해석]`으로 분리한다. 원문을 열람하지 못한 항목은 본문(1~2장)에 싣지 않는다. 공개 출처로 확인 불가한 항목은 빈 칸 없이 `정보 미확인 (사유: ...)`으로 표기한다. 제외 관할권(`CN`) 소스는 본문 인용을 금지한다.

---

## 0. 이번 주 요약

| 항목 | 값 |
|---|---|
| 수집 기간 | 기준선 첫 실행 스윕 (`last_cutoff=null`) — 2026-12-25 10:51 (KST) 기준 전체 레지스트리 스윕 |
| 직전 cutoff | 없음 (첫 실행) |
| 신규 cutoff (성공 소스 기준) | `2026-12-25T01:51:12Z` |
| 성공적으로 커버된 소스 | `69` / `69` (검증 통과 레지스트리 69건 + 보조 1차 지원 문서 원문 추출) |
| 실패·미확인 소스 | 후보 외곽 실패 10건 + 추가 확인 중 실패 2건(`samsungsvc.co.kr` 502, `privacy.samsung.com` SPA) → 5장 상세 기재 |
| material 이벤트 | `10`건 (주력·글로벌 8건 + 보조 2건) |

**한 줄 요약**: 2027년 1월 1일 미국 캘리포니아 신규 18세 미만 계정 연령 확인 발효를 1주일 앞두고 Apple(`Declared Age Range API`·iOS 27 Screen Time)과 Google(`Ask Family Link`·`Play Age Signals API`)이 OS·AI 기반 보호자 제어 경쟁을 가속하고 있으며, 브라질 ANPD도 연령 확인 가이드 공표와 ECA Digital 일정 갱신에 나섰다 [1][2][3][4][5].

> 주의: 실패한 소스는 "뉴스가 없었다"는 뜻이 아니라 **커버리지 미확인**이다. 실패 소스는 5장에 모두 남겼으며, 실패 소스의 cutoff는 전진시키지 않는다.

---

## 1. 주력 관할권 이벤트 (KR · US · EU · UK · LATAM · GLOBAL)

### 1.1 US (CA·TX) — Apple, 2027-01-01 캘리포니아 18세 미만 보호자 연령 확인 및 연령 범주 자동 공유 시행 임박

- **회사**: Apple
- **분류**: `age_assurance_policy` — 연령 확인·앱스토어 정책
- **발생일 / 게시일**: 시행일 2027-01-01 (텍사스 2026-06-04 시행 완료, 2026-12-25 원문 확인)
- **1차 소스**: [Age assurance frameworks and updates - Apple Developer](https://developer.apple.com/support/age-assurance/) (확인: `2026-12-25 01:51 UTC`) [1]
- **교차 확인**: 없음 (Apple 공식 개발자 1차 문서 직접 열람)
- **무엇이 바뀌었나 (사실)**: Apple은 2027년 1월 1일부터 캘리포니아에서 새로 생성되는 모든 18세 미만 Apple 계정에 대해 부모·보호자의 연령 확인을 의무화하고, 개발자가 `Declared Age Range API`로 요청 시 연령 범주를 자동 공유한다(iOS/iPadOS/macOS 27.3+ 필요) [1]. 한편 앨라배마(HB161)는 세부 규칙 제정 대기로 적용을 일시 보류했으며, 텍사스(2026-06-04 시행)에서는 18세 미만 가족 공유 가입·`PermissionKit(Significant Change API)` 재동의·동의 철회(`RESCIND_CONSENT`)가 가동 중이다 [1].
- **왜 중요한가 (해석)**: [해석] 캘리포니아 시행이 일주일 앞으로 다가오면서 "18세 미만 계정 생성 시 보호자 연령 확인 + OS/스토어 API 자동 연령 범주 전달"이 미국 시장의 사실상 표준으로 굳어지고 있다. 삼성 MX사업부도 미국향 Samsung Account·Galaxy Store의 18세 미만 연령 확인 및 API 대응 일정을 즉시 점검해야 한다.
- **확신도**: `high`
- **후속 관찰**: 2027년 1월 1일 이후 캘리포니아 실제 온보딩 UX 변화 및 유타·루이지애나·앨라배마 시행 공지.

### 1.2 US / GLOBAL — Google, Gemini 기반 대화형 보호자 제어 `Ask Family Link` 출시

- **회사**: Google
- **분류**: `parental_control_product` — 보호자 통제·자녀 계정 기능
- **발생일 / 게시일**: 2026-12-01
- **1차 소스**: [Ask Family Link: Manage parental controls just by asking - Google Blog](https://blog.google/innovation-and-ai/technology/families/ask-family-link-parental-controls/) (확인: `2026-12-25 01:51 UTC`) [2]
- **교차 확인**: 없음 (Google 공식 블로그 1차 문서 직접 열람)
- **무엇이 바뀌었나 (사실)**: Google은 2026년 12월 1일 Family Link 앱 내 Gemini 기반 대화형 도우미 `Ask Family Link`를 미국 영어로 우선 출시했다 [2]. 부모는 채팅으로 자녀 화면 시간 패턴을 파악하거나 "저녁 식사 동안 폰 잠금", "취침 시간 오후 8시로 변경", "보너스 30분 추가" 등을 즉시 적용할 수 있으며, 자녀 화면 시간 및 보호자 설정 데이터는 생성형 AI 모델 학습에 사용하지 않는다고 명시했다 [2].
- **왜 중요한가 (해석)**: [해석] 보호자 통제 UX의 경쟁 축이 "세부 메뉴 깊이"에서 "자연어 1단계 제어와 AI 기반 육아 인사이트"로 이동했다. 삼성도 향후 Galaxy AI를 보호자용 가족 관리 도우미로 확장할 때 "자녀 데이터 AI 미학습"을 전면에 내세워 신뢰를 확보해야 한다.
- **확신도**: `high`
- **후속 관찰**: 한국어(`KR`) 및 비영어권 출시 일정, 부모 사용성 반응.

### 1.3 GLOBAL / LATAM — Google, `Play Age Signals API` 브라질 선출시 후 글로벌 확대 발표

- **회사**: Google
- **분류**: `age_assurance_policy` — 연령 확인·앱스토어 정책
- **발생일 / 게시일**: 게시일 미표기 (2026년 하반기 발표, 2026-12-25 원문 확인)
- **1차 소스**: [Google Play에서 더 안전하고 연령에 적합한 환경 제공 - Android Developers' Blog](https://developer.android.com/blog/posts/delivering-safer-age-appropriate-experiences-on-google-play?hl=ko&auto_signin=false) (확인: `2026-12-25 01:51 UTC`) [3]
- **교차 확인**: 없음 (Android 공식 개발자 블로그 직접 열람)
- **무엇이 바뀌었나 (사실)**: Google은 브라질에서 먼저 제공 중인 `Google Play Age Signals API`를 호주·캐나다에 이어 전 세계 Play 개발자와 이용자로 확대한다고 발표했다 [3]. 부모는 Family Link 앱 한 곳에서 자녀 연령대 공유 여부를 관리하며 기본값은 비공유다 [3].
- **왜 중요한가 (해석)**: [해석] Android 생태계에서 Google Play가 연령 신호 표준 허브를 선점함에 따라, 갤럭시 기기 내 Galaxy Store 배포 앱과 Samsung Account가 Google Play Age Signals와 어떻게 연동하거나 자체 보완할지 아키텍처 결정이 필요하다.
- **확신도**: `high`
- **후속 관찰**: 브라질 외 주력 관할권(US·EU·UK·KR) 정식 개방 시점 및 Play Console 정책 의무화 여부.

### 1.4 LATAM (BR) — 브라질 ANPD, 연령 확인 메커니즘 가이드 발표 및 ECA Digital 보고 일정 갱신

- **회사**: 브라질 개인정보보호당국 (ANPD)
- **분류**: `regulation_legislation` — 법령·가이드라인 제개정
- **발생일 / 게시일**: 게시일 미표기 (2026년 4분기 공지, 2026-12-25 원문 확인)
- **1차 소스**: [Agência Nacional de Proteção de Dados - Inicial](https://www.gov.br/anpd/pt-br) (확인: `2026-12-25 01:51 UTC`) [4]
- **교차 확인**: [Brazil's ECA Digital: Is Child Safety Now a Product Requirement? - INPLP](https://www.inplp.com/publications/brazil-s-eca-digital-is-child-safety-now-a-product-requirement) (발행일: 2026-10-08, 확인: `2026-12-25 01:51 UTC`) [6]
- **무엇이 바뀌었나 (사실)**: 브라질 ECA Digital(법률 제15,211/2025호, 2026-03-17 발효) 집행기관인 ANPD는 공식 포털에서 **연령 확인 메커니즘 가이드(Guia sobre Mecanismos de Aferição de Idade)** 발간과 플랫폼 적응 기한 연장, ECA Digital 투명성 보고서 일정 갱신, 그리고 "아동·청소년의 안전한 디지털 게임 이용"을 주제로 한 규제 샌드박스 2(Sandbox 2) 추진을 공지했다 [4][6]. 앞서 ANPD는 37개 기업 모니터링과 앱스토어·OS·생성형 AI 점검을 전개하고 Discord 브라질 라이브 스트리밍을 예방 중단한 바 있다 [6].
- **왜 중요한가 (해석)**: [해석] 브라질은 남미 최대 모바일 시장이자 OS·앱스토어 연령 신호 API를 법제화한 핵심 관할권이다. 연장된 적응 기한이 끝나기 전에 갤럭시 단말·Galaxy Store의 브라질 ECA Digital(16세 이하 보호자 연결·연령 신호·포르투갈어 보고) 대응을 완료해야 한다.
- **확신도**: `high`
- **후속 관찰**: ANPD 최종 연령 확인 가이드 세부 요건 및 2027년 초 본격 제재 개시 동향.

### 1.5 US / GLOBAL — Samsung *(자사 공개 문서)*, One UI 9.0+ `Allowed apps` 확장 반영 가족 가이드 갱신

- **회사**: Samsung *(공개 문서 기준)*
- **분류**: `parental_control_product` — 보호자 통제·자녀 계정 기능
- **발생일 / 게시일**: 2026-12-07
- **1차 소스**: [Manage Family groups and parental controls with your Samsung Account - Samsung US Support](https://www.samsung.com/us/support/answer/ANS10002400/) (확인: `2026-12-25 01:51 UTC`) [7]
- **교차 확인**: 없음 (자사 공식 공개 지원 문서 직접 열람)
- **무엇이 바뀌었나 (사실)**: 2026년 12월 7일 갱신된 삼성 미국 공식 지원 문서는 One UI 9.0 이상 기기에서 Samsung Account 보호자 통제의 허용 앱 범위가 기존 `Allowed Samsung apps`(One UI 8.5 이하)에서 `Allowed apps`로 확장되었음을 명시했다 [7]. Samsung Account 앱 15.8.0 이상에서 청소년의 메시지/QR 초대 수락과 자녀 기기의 `Ask in message` / `Ask in person` 승인 요청을 지원한다 [7].
- **왜 중요한가 (해석)**: [해석] One UI 9.0의 `Allowed apps` 확장은 자사 보호자 통제가 삼성 기본 앱 한계를 넘어 범용 앱 제어로 나아가는 중요한 진전이다. 다만 13~17세 기본 OFF 구조와 비삼성 폰 보호자 원격 제어 부재가 여전히 경쟁사 대비 개선 과제로 남아 있다.
- **확신도**: `high`
- **후속 관찰**: 한국어 공식 지원 문서 반영 여부 및 One UI 9.0 글로벌 배포에 따른 보호자 피드백.

### 1.6 GLOBAL — Apple, iOS 27 Screen Time 전면 업그레이드 (`Ask to Browse`·`Time Allowances`·AI 통제)

- **회사**: Apple
- **분류**: `parental_control_product` — 보호자 통제·자녀 계정 기능
- **발생일 / 게시일**: 게시일 미표기 (자녀 계정 가이드 2026-12-14 갱신, 2026-12-25 원문 확인)
- **1차 소스**: [Set up parental controls to manage your child's iPhone or iPad - Apple Support](https://support.apple.com/en-us/105121) (확인: `2026-12-25 01:51 UTC`) [5]
- **교차 확인**: [Child Safety - Apple](https://www.apple.com/child-safety/) 및 [Create an Apple Account for your child or teen](https://support.apple.com/en-us/102617) (2026-12-14) [8][9]
- **무엇이 바뀌었나 (사실)**: Apple은 iOS 27·iPadOS 27·macOS 27·watchOS 27·visionOS 27의 신규 Screen Time에서 13세 미만 기본 ON `Ask to Browse`(Safari 등), 18세 미만 기본 ON `Limit Adult Websites`, 임상 연구 기반 `Time Allowances`, 등교 전/중/후 `Screen Time Schedules`, 잔혹·폭력 탐지까지 확대한 `Communication Safety`, Siri·Apple Intelligence(`Writing Assistance`, `Image Creation`) 항목별 차단을 제공한다 [5][8].
- **왜 중요한가 (해석)**: [해석] Apple은 웹 승인(`Ask to Browse`), 멀티모달 유해 미디어 차단(`Communication Safety`), 생성형 AI 통제를 단일 Screen Time 허브와 기본 ON 정책으로 결합해 규제 대응과 부모 체감 안심을 동시에 끌어올렸다.
- **확신도**: `high`
- **후속 관찰**: 타 브라우저의 `Ask to Browse` 지원 확산 및 EU 내 Siri AI 제공 일정.

### 1.7 KR — 개인정보보호위원회(PIPC), 아동·청소년 개인정보 보호 및 권리행사 강화 추진

- **회사**: 한국 개인정보보호위원회 (PIPC)
- **분류**: `regulation_legislation` — 법령·가이드라인 제개정
- **발생일 / 게시일**: 게시일 미표기 (2026-12-25 공식 누리집 공지 확인)
- **1차 소스**: [개인정보보호위원회 공식 누리집](https://pipc.go.kr/np/) (확인: `2026-12-25 01:51 UTC`) [10]
- **교차 확인**: 없음 (규제기관 공식 포털 직접 열람)
- **무엇이 바뀌었나 (사실)**: 개인정보보호위원회는 공식 누리집 주요 정책 안건으로 "아동·청소년의 개인정보는 더 안전하게, 개인정보 권리행사는 더 쉽게"를 게시하고 있으며, 개인정보 열람요구·침해신고·영향평가 및 안전조치 의무 위반 과징금 집행을 지속하고 있다 [10].
- **왜 중요한가 (해석)**: [해석] 국내에서도 자녀·청소년 본인과 법정대리인의 개인정보 열람·삭제·동의 철회 접근성("권리행사는 더 쉽게")이 핵심 심사 포인트로 부각되므로, 현재 웹 로그인을 요구하는 Samsung 자녀 계정 삭제 UX의 모바일 인앱 간소화가 시급하다.
- **확신도**: `medium`
- **후속 관찰**: PIPC 아동·청소년 개인정보 보호 세부 보도자료 및 시행령 개정 공고.

### 1.8 EU & UK — DSA 미성년자 보호 가이드라인 및 영국 Online Safety Act 아동 보호 의무 기준선 가동

- **회사**: EU 집행위원회 / 영국 DSIT
- **분류**: `regulation_legislation` — 법령·가이드라인 제개정
- **발생일 / 게시일**: EU 2025-07-14 공포 / UK 발효 중 (2026-12-25 원문 확인)
- **1차 소스**: [Commission publishes guidelines on the protection of minors - European Commission](https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-protection-minors) 및 [Keeping children safe online - GOV.UK](https://www.gov.uk/government/news/keeping-children-safe-online-changes-to-the-online-safety-act-explained) (확인: `2026-12-25 01:51 UTC`) [11][12]
- **교차 확인**: [Better Internet for Kids (EU BIK+)](https://better-internet-for-kids.europa.eu/en) [13]
- **무엇이 바뀌었나 (사실)**: EU DSA 제28조 가이드라인은 미성년자 계정 기본 비공개, 과도한 사용 유도(스트릭·자동재생·푸시) 기본 비활성화, AI 챗봇 안전장치, EU 디지털 신원지갑·연령 확인 블루프린트를 제시했다 [11]. 영국 Online Safety Act는 신뢰형 연령 확인(일일 500만 건 추가 확인 발생), 낯선 성인 DM 차단, VPN 우회 조장 금지를 시행 중이며 위반 시 글로벌 매출 10% 또는 1,800만 파운드 제재가 가능하다 [12].
- **왜 중요한가 (해석)**: [해석] EU·UK 모두 "연령 확인 + 중독적 설계 금지 + AI 챗봇 보호"를 동시 요구함에 따라, Google(EEA·UK 감독 계정 Gemini 미제공)과 Apple(EU Siri AI 초기 미제공)처럼 삼성도 유럽향 Galaxy AI 및 커뮤니티·스토어 기능에 지역별 규제 분기를 선제 설계해야 한다.
- **확신도**: `high`
- **후속 관찰**: EU 연령 확인 앱 정식 배포 일정 및 영국 16세 미만 SNS 제한 추가 입법 동향.

---

## 2. 보조 관할권 이벤트 (SEA · MENA)

| 관할권 | 회사 | 분류 | 핵심 변경 사실 (출처) | 시사점 [해석] | 확신도 |
|---|---|---|---|---|---|
| **SEA (ID · SG)** | Apple / 싱가포르 IMDA | `age_assurance_policy` | Apple은 인도네시아 Apple 계정에 신규 연령 보증 요건이 곧 적용된다고 공식 공지했으며 [1], 싱가포르 IMDA는 앱 유통 서비스 온라인 안전 실행규범을 운영 중이다 [14]. | [해석] 동남아에서도 싱가포르 앱스토어 규범에 이어 인도네시아가 연령 보증 의무화에 합류하므로 Galaxy Store의 SEA 연령 보증 대응 우선순위를 상향할 필요가 있다. | `high` |
| **MENA (AE)** | Apple / UAE TDRA | `age_assurance_policy` | Apple은 UAE Apple 계정에 신규 연령 보증 요건이 곧 적용된다고 공식 공지했으며 [1], UAE TDRA가 국가 디지털 안전 정책을 관할한다 [15]. | [해석] 중동 핵심 시장인 UAE까지 OS·계정 단위 연령 보증이 확산되고 있어, MENA 권역 역시 글로벌 연령 보증 정책 엔진의 필수 지원 지역에 포함해야 한다. | `high` |

---

## 3. 경쟁사별 대응 매트릭스

| 회사 | 규제 대응·연령 보증 | 보호자 통제·가족 서비스 | 요금제·프로모션·마케팅 | 핵심 1차 출처 |
|---|---|---|---|---|
| **Google** | Play Age Signals API 브라질→글로벌 확대; EEA·UK 감독 계정 Gemini 미제공 [3][16] | `Ask Family Link` AI 대화형 제어 출시(2026-12-01); Gemini 13세 미만 부모 옵트인+필터 [2][16] | Google One AI Plus(2TB)/Pro(5TB) 최대 5인 스토리지 공유; "AI로 쉬운 부모 관리" 소구 [2][17] | [2][3][16][17] |
| **Apple** | `Declared Age Range API`·`PermissionKit`으로 TX(시행)·CA(2027-01-01)·BR·ID·UAE 대응 [1] | iOS 27 Screen Time(`Ask to Browse`, `Time Allowances`, `Comm. Safety`, Siri/AI 차단) [5][8] | Apple One Family($27.95)/Premier($39.95)+신규 기기 3개월 무료; 교육 할인 부모 포함 [18][19] | [1][5][8][18][19] |
| **Xiaomi** | 글로벌 개인정보방침(12절)·Trust Center 운영; 자체 OS 연령 보증 API 미확인 [20] | 단말 Digital Health에서 Google Family Link 연동 방식 유지 [21] | KR·UK·MX·SG·AE 공식 직판 스토어 운영; 가족 전용 프로모션 미확인 | [20][21] |
| **Huawei** | 글로벌 개인정보방침 내 AI 학습 거부권·개인정보 제거 명시 [22] | AppGallery 개발자 포털 운영; 글로벌 Digital Balance·연령 등급 원문 도달 실패(5장) | 글로벌 뉴스룸·지역 사이트 운영; 가족 전용 프로모션 미확인 | [22] |
| **Samsung *(공개 문서 기준)*** | 13세 미만 신용카드 CVV 본인확인; 자체 OS 연령 신호 API 미확인 [7] | 2026-12-07 가이드 갱신: One UI 9.0+ `Allowed apps` 확장; Samsung Kids·SmartThings QR 공유 [7][23] | 갤럭시 캠퍼스(최대 50% 교육할인)·스마트태그2 사은품 배너; 통합 가족 구독 번들 미확인 | [7][23] |

---

## 4. 시사점 [해석]

- **보호자 통제·규제 대응 플로우 관점**: [해석] 2027년 1월 1일 캘리포니아 시행과 브라질 ANPD 가이드 이행을 계기로 **13~17세 청소년 계정 자동 기본 보호 + OS/스토어 프라이버시 보호형 연령 신호 + 보호자 동의 철회**가 글로벌 최소 요건이 되었다. 삼성은 One UI 9.0의 `Allowed apps` 확장을 발판으로 13~17세 기본 보호, Galaxy AI 미성년자 제어 토글, 비삼성 보호자용 원격 승인 채널을 최우선 로드맵에 올려야 한다.
- **가족 사용자 갤럭시 락인 전략 관점**: [해석] Apple(`Apple Watch For Your Kids` 한국 미지원)과 Google(`iOS 자녀 기기 감독 불가`)의 공백을 파고들어, 한국 시장에서는 **Galaxy Watch 독립 키즈 경험 + Samsung Kids + SmartThings(가족 위치/홈) + 갤럭시 캠퍼스(부모 구매 확대)**를 단일 "삼성 가족 허브"로 결속하는 전략이 가장 높은 락인 효과를 기대할 수 있다.
- **우선 검토 액션**: [해석] ① 미국(CA/TX)·브라질·인도네시아·UAE 대상 Galaxy Store 및 Samsung Account 연령 보증 갭 점검 ② `account.samsung.com` 웹 로그인을 요구하는 자녀 계정 삭제·관리 흐름의 모바일 인앱 전환 ③ `Ask Family Link`에 대응하는 Galaxy AI 기반 부모 안심 리포트·자연어 제어 PoC 검토.

---

## 5. 커버리지 공백

> **필수 절 — 비워둘 수 없음**: 아래 소스는 이번 첫 실행 스윕에서 직접 도달 실패 또는 JS 셸로 원문을 확보하지 못한 항목이다. 이는 "뉴스 없음"이 아니라 **커버리지 미확인** 상태이며, 해당 소스의 cutoff는 전진시키지 않는다.

| 소스 ID | 관할권 | URL | 실패 사유 (HTTP 코드 / 차단 / 타임아웃 등) | 다음 틱 조치 |
|---|---|---|---|---|
| `google-ads-transparency` | GLOBAL | `https://adstransparency.google.com/` | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: JS SPA 빈 제목) | cutoff 유지, 헤드리스 렌더링 경로 적용 |
| `huawei-appgallery-age-rating` | GLOBAL | `https://developer.huawei.com/consumer/en/doc/app/50125` | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: SPA JS 셸 `Document`) | cutoff 유지, 헤드리스 렌더링 경로 적용 |
| `huawei-digital-balance-support` | GLOBAL | `https://consumer.huawei.com/en/support/content/en-us15762333/` | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: 검색 페이지 리다이렉트) | cutoff 유지, 공식 최신 지원 URL 재탐색 |
| `reg-us-ftc-coppa` | US | `https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa` | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: HTTP 404; eCFR 원문으로 대체 확인) | cutoff 유지, FTC 신규 경로 확인 |
| `reg-us-ftc-press` | US | `https://www.ftc.gov/news-events/news/press-releases` | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: HTTP 404) | cutoff 유지, FTC RSS/신규 경로 탐색 |
| `reg-uk-ofcom-online-safety` | UK | `https://www.ofcom.org.uk/online-safety` | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: Cloudflare HTTP 403; GOV.UK로 일부 대체) | cutoff 유지, 헤드리스 브라우저 경로 검토 |
| `reg-uk-ico-childrens-code` | UK | `https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/` | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: Cloudflare HTTP 403) | cutoff 유지, 헤드리스 브라우저 경로 검토 |
| `reg-latam-co-sic` | LATAM | `https://www.sic.gov.co/` | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: 20초 타임아웃) | cutoff 유지, 다음 틱 재시도 |
| `reg-sea-my-mcmc` | SEA | `https://www.mcmc.gov.my/en/home` | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: Cloudflare HTTP 403) | cutoff 유지, 헤드리스/대체 경로 검토 |
| `reg-mena-sa-cst` | MENA | `https://www.cst.gov.sa/en/Pages/default.aspx` | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: 20초 타임아웃) | cutoff 유지, 다음 틱 재시도 |
| `samsung-svc-kr-child` *(보조)* | KR | `https://www.samsungsvc.co.kr/solution/1327287` | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: HTTP 502 시스템 점검) | 다음 틱 재시도 |
| `samsung-privacy-global` *(본문)* | GLOBAL | `https://privacy.samsung.com/` | 정보 미확인 (사유: 소스 도달 실패 — 커버리지 미확인: SPA 본문 15자 미추출) | 헤드리스 렌더링 경로 적용 |

---

## 6. 관찰 중 (material 미달)

| 회사 / 기관 | 관할권 | 항목 요약 | 미달 사유 | 출처 |
|---|---|---|---|---|
| EU / TikTok | EU | TechCrunch 정책 섹션 헤드라인에 EU의 TikTok '중독적 설계' 20억 달러 제재 보도 노출 | 2차 매체 목록 헤드라인만 확인, EU 집행위 1차 원문 미열람(`source_authority < 2`, `confidence < 2`) | [24] |
| US FTC / 텍사스주 / Roblox | US | TechCrunch 정책 섹션 헤드라인에 FTC의 Roblox 아동 안전 제소 및 텍사스주 7,500만 달러 합의 보도 노출 | 2차 매체 목록 헤드라인만 확인, FTC·텍사스 법무부 1차 원문 미열람(`confidence < 2`) | [24] |
| IAPP 분석 | GLOBAL | 2026년 아동 프라이버시 동향 및 중남미 사이버보안·베트남 데이터 보안법 분석 기사 노출 | 2차 분석 기사 목록 제목만 확인, 1차 법령 원문 미열람(`confidence < 2`) | [25] |

---

## 7. 실행 기록

- **실행 시각 (UTC)**: `2026-12-25T01:51:12Z`
- **실행 유형**: `first_full_sweep`
- **적용 cutoff 변경**: `null` → `2026-12-25T01:51:12Z` *(성공적으로 커버된 레지스트리 69건에만 전진; 5장 실패 소스는 cutoff 미전진)*
- **워치 계약 파일**: `watches/mx-family-safety.json`
- **검증 게이트 결과**: `verify_citations.py` (`OK`), `verify_watch_contract.py` (`OK`)

---

## 8. 출처 목록

### Sources

[1] https://developer.apple.com/support/age-assurance/ — Age assurance frameworks and updates (Apple Developer Support) | 발행일: 게시일 미표기 | 원문 열람
[2] https://blog.google/innovation-and-ai/technology/families/ask-family-link-parental-controls/ — Ask Family Link: Manage parental controls just by asking (Google Blog) | 발행일: 2026-12-01 | 원문 열람
[3] https://developer.android.com/blog/posts/delivering-safer-age-appropriate-experiences-on-google-play?hl=ko&auto_signin=false — Google Play에서 더 안전하고 연령에 적합한 환경 제공 (Android Developers' Blog) | 발행일: 게시일 미표기 | 원문 열람
[4] https://www.gov.br/anpd/pt-br — Agência Nacional de Proteção de Dados (ANPD) | 발행일: 게시일 미표기 | 원문 열람
[5] https://support.apple.com/en-us/105121 — Set up parental controls to manage your child's iPhone or iPad (Apple Support) | 발행일: 게시일 미표기 | 원문 열람
[6] https://www.inplp.com/publications/brazil-s-eca-digital-is-child-safety-now-a-product-requirement — Brazil's ECA Digital: Is Child Safety Now a Product Requirement? (INPLP) | 발행일: 2026-10-08 | 원문 열람
[7] https://www.samsung.com/us/support/answer/ANS10002400/ — Manage Family groups and parental controls with your Samsung Account (Samsung US Support) | 발행일: 2026-12-07 | 원문 열람
[8] https://www.apple.com/child-safety/ — Child Safety (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[9] https://support.apple.com/en-us/102617 — Create an Apple Account for your child or teen (Apple Support) | 발행일: 2026-12-14 | 원문 열람
[10] https://pipc.go.kr/np/ — 개인정보보호위원회 공식 누리집 | 발행일: 게시일 미표기 | 원문 열람
[11] https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-protection-minors — Commission publishes guidelines on the protection of minors (DSA) | 발행일: 2025-07-14 | 원문 열람
[12] https://www.gov.uk/government/news/keeping-children-safe-online-changes-to-the-online-safety-act-explained — Keeping children safe online: changes to the Online Safety Act explained (GOV.UK) | 발행일: 게시일 미표기 | 원문 열람
[13] https://better-internet-for-kids.europa.eu/en — Better Internet for Kids (EU BIK+) | 발행일: 게시일 미표기 | 원문 열람
[14] https://www.imda.gov.sg/resources/press-releases-factsheets-and-speeches/press-releases/2025/online-safety-code-of-practice-for-app-distribution-services — New Online Safety Code of Practice for App Distribution Services (IMDA) | 발행일: 2025-01-15 | 원문 일부만 열람
[15] https://tdra.gov.ae/en/ — Telecommunications and Digital Government Regulatory Authority (UAE TDRA) | 발행일: 게시일 미표기 | 원문 열람
[16] https://support.google.com/families/answer/16109150?hl=en — Guide your child's Gemini Apps experience (Google For Families Help) | 발행일: 게시일 미표기 | 원문 열람
[17] https://one.google.com/about/plans — Plans & Pricing (Google One) | 발행일: 게시일 미표기 | 원문 일부만 열람
[18] https://www.apple.com/apple-one/ — Apple One (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[19] https://www.apple.com/us-edu/store — Education Pricing and Student Discounts (Apple US) | 발행일: 게시일 미표기 | 원문 열람
[20] https://privacy.mi.com/all/en_US/ — Privacy at Xiaomi (Global) | 발행일: 게시일 미표기 | 원문 열람
[21] https://www.mi.com/au/support/guidance/parental_control/ — How to set up and use parental controls on Xiaomi products (Xiaomi Support) | 발행일: 게시일 미표기 | 원문 열람
[22] https://consumer.huawei.com/en/privacy/privacy-statement-huawei/ — Privacy Statement (HUAWEI Global) | 발행일: 게시일 미표기 | 원문 열람
[23] https://www.samsung.com/sec/apps/samsung-kids/ — Samsung Kids (Samsung 대한민국) | 발행일: 게시일 미표기 | 원문 열람
[24] https://techcrunch.com/category/government-policy/ — Tech Policy & Government (TechCrunch) | 발행일: 게시일 미표기 | 원문 일부만 열람
[25] https://iapp.org/news — News (IAPP) | 발행일: 게시일 미표기 | 원문 일부만 열람
