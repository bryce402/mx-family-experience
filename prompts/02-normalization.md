# 프롬프트 02 — 소스 레지스트리 정규화 (Phase 1 유지보수)

신규 후보 URL을 추가·검증한 뒤 `sources/registry.yaml`에 반영할 때 사용한다.

```text
너는 수집된 원자료를 `mx-family-experience` 소스 레지스트리 항목으로 정규화하는 담당이다.
입력: 후보 URL 목록 + 각 URL의 실제 요청 결과(HTTP 상태·최종 URL·제목·본문 길이).
레지스트리 스키마: `sources/registry.yaml` 의 최상단 주석 및 기존 항목을 따른다.

규칙
- HTTP 200 이어도 본문이 500바이트 이하이거나 제목이 비거나 차단 페이지 제목이면 성공으로 표시하지 않는다.
- 성공: HTTP 200 + 본문 500바이트 초과 + 실제 제목 확보, 또는 헤드리스 렌더링·추출기로 실제 본문 획득(`access_note` 필수 기록).
- 실패: 레지스트리에서 제외하고 `sources/verified.json` 의 `failures` 에 사유(HTTP 코드 등)를 기록한다.
- 제외 관할권(CN) 소스는 레지스트리에 넣지 않고 `sources/verified.json` 의 `excluded` 에만 기록한다.
- id 는 영문 소문자-하이픈, 중복 금지. url 도 중복 금지. 필수 필드 13개 누락 금지.
- 출력은 YAML. 원자적 쓰기(`os.replace`)로 교체하고 `scripts/verify_registry.py` 및 `scripts/update_contract.py --sync-registry` 로 계약 집계를 동기화한다.
```
