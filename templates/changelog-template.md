# 변경 로그 — `{{DATE}}` (`{{MODE}}`)

- **파이프라인**: `mx-family-experience`
- **실행 시각 (UTC / KST)**: `{{RUN_AT_UTC}}` / `{{RUN_AT_KST}}`
- **실행 모드**: `{{MODE}}` (`daily_newsroom` | `weekly_full`)
- **cutoff 변경**: `{{PREV_CUTOFF}}` → `{{NEW_CUTOFF}}` *(성공 소스만 전진)*
- **백업 보관 위치**: `live/history/{{DATE}}-*.md`
- **갱신된 `live/` 문서**: `{{UPDATED_LIVE_DOCS}}`

---

## 0. 실행 요약

| 항목 | 값 |
|---|---|
| 성공적으로 커버된 소스 | `{{SOURCES_COVERED}}` / `{{SOURCES_TOTAL}}` |
| 실패·미확인 소스 | `{{SOURCES_FAILED}}`건 (→ 3장 커버리지 공백, cutoff 미전진) |
| 반영된 material 이벤트 | `{{MATERIAL_COUNT}}`건 |
| 관찰 중 (기준 미달) | `{{WATCHING_COUNT}}`건 (→ 4장) |

> 주의: 실패한 소스는 "뉴스 없음"이 아니라 **커버리지 미확인**이다. 실패가 0건이어도 3장에 반드시 명시한다.

---

## 1. 반영된 변경 이벤트 (주력 관할권 · 글로벌)

### 1.1 [`{{JURISDICTION}}`] `{{EVENT_TITLE}}`
- **대상 / 분류**: `{{COMPANY}}` / `{{CATEGORY_ID}}` (`{{CATEGORY_LABEL}}`)
- **발생일**: `{{EVENT_DATE}}`
- **1차 소스**: [`{{SOURCE_TITLE}}`]({{SOURCE_URL}}) (확인: `{{VERIFIED_AT_UTC}}` UTC) `[1]`
- **교차 확인**: `{{CROSS_CHECK_OR_NONE}}`
- **변경 사실**: `{{WHAT_CHANGED_FACT}}`
- **반영된 `live/` 문서**: `{{ROUTED_LIVE_DOCS}}`
- **시사점**: `{{WHY_IT_MATTERS_INTERPRETATION}}`

---

## 2. 반영된 변경 이벤트 (보조 관할권: SEA · MENA)

| 관할권 | 대상 | 변경 사실 (1차 출처) | 반영된 `live/` 문서 | 시사점 |
|---|---|---|---|---|
| `{{JUR}}` | `{{COMPANY}}` | `{{FACT_SUMMARY}}` `[n]` | `{{ROUTED_LIVE_DOCS}}` | `{{INTERPRETATION}}` |

---

## 3. 커버리지 공백 (cutoff 미전진)

> **필수 절 — 비워둘 수 없음**: 실패가 0건이어도 반드시 "이번 틱 실패 소스 없음"이라고 명시한다.

| 소스 ID | 관할권 | URL | 실패 사유 | 다음 틱 조치 |
|---|---|---|---|---|
| `{{SOURCE_ID}}` | `{{JUR}}` | `{{URL}}` | `정보 미확인 (사유: 소스 도달 실패 — {{REASON}})` | cutoff 유지, 다음 틱 재시도 |

---

## 4. 관찰 중 (material 미달)

| 대상 | 관할권 | 항목 요약 | 미달 사유 | 출처 |
|---|---|---|---|---|
| `{{ENTITY}}` | `{{JUR}}` | `{{SUMMARY}}` | `{{BELOW_THRESHOLD_REASON}}` | `[n]` |

---

## 5. 출처 목록

### Sources

[1] https://example.com/source — 제목 | 발행일: YYYY-MM-DD | 원문 열람
