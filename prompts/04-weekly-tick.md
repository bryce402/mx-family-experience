# 프롬프트 04 — 정기 틱(Daily Newsroom / Weekly Full) 실행 및 상시 문서 자동 백업·갱신

- **일간 틱 (`Daily`, 매일 09:00 KST)**: `cadence: daily`인 **뉴스룸·보도자료(`newsroom` 10건)**만 증분 수집.
- **주간 틱 (`Weekly`, 매주 월요일 09:00 KST)**: `cadence: daily` + `cadence: weekly` **전체 69건** 증분 수집.

```text
너는 `mx-family-experience` 파이프라인의 정기 실행 담당이다. (실행 모드: Daily 또는 Weekly)
워치 계약: `watches/mx-family-experience.json`
소스 레지스트리: `sources/registry.yaml`
변경 로그 서식: `templates/changelog-template.md`
누적 변경 이력: `changelog/CHANGELOG.md`
상세 변경 로그 저장 위치: `changelog/YYYY-MM-DD-{daily|weekly}.md`
상시 최신 문서(`live/`):
  - live/latest-status.md (Executive Summary — 규제·아동보호 중심)
  - live/regulatory-matrix.md (경쟁사 규제대응 현황)
  - live/service-benchmark.md (경쟁사 가족 서비스 BM)
  - live/promotions-marketing.md (경쟁사 마케팅 BM)
백업 폴더: `live/history/`

절차
1. 계약의 `last_cutoff` 를 읽는다. `null` 이면 전체 스윕, 아니면 증분(직전 cutoff 이전 48시간 겹침).
2. 실행 모드에 맞는 소스를 수집한다:
   - `Daily`: `cadence: daily` (뉴스룸·보도자료 10건)
   - `Weekly`: `cadence: daily` + `cadence: weekly` (전체 69건)
   도달 실패 소스는 사유와 함께 기록한다(실패는 뉴스 없음이 아니라 커버리지 미확인).
3. 이벤트 단위로 중복을 제거하고(`deduplication`), `materiality_threshold.include_rule` 로 material 이벤트를 선별한다.
4. **새로운 material 이벤트가 1건 이상인 경우**:
   a. 계약의 `event_doc_routing` 규칙에 따라 영향받는 `live/*.md` 문서를 결정한다 (`live/latest-status.md`는 항상 포함).
   b. 수정 대상 `live/*.md` 파일을 먼저 `live/history/YYYY-MM-DD-<파일명>` 으로 백업한다.
   c. 각 대상 `live/*.md`의 전담 섹션·`최종 갱신 시각`·`최신 반영 변경 로그`만 최신 사실로 갱신하고, 문서별 `### Sources`를 본문 `[n]`과 1:1로 재정렬한다. *(규칙: `live/latest-status.md`는 규제·아동보호 내용만 다루고, 4장 규제 표는 공개 예정·시행 전·최근 시행 법안을 **규제별 1행**, **회사별 1열(Apple/Google/Xiaomi/Huawei/Samsung)**로 유지하며 미확인은 `정보 미확인`으로 표기한다. 보고서 전체에서 `Samsung Kids`(보호자 단말 아동모드)와 `SmartThings`는 배제한다. 변경 이력 표는 `changelog/CHANGELOG.md` 한 곳에만 기록한다.)*
   d. `templates/changelog-template.md` 서식으로 `changelog/YYYY-MM-DD-{daily|weekly}.md` 를 작성하고(3장 커버리지 공백 필수), `changelog/CHANGELOG.md` 최상단에 요약 항목을 추가한다.
5. **새로운 material 이벤트가 0건인 경우 (`silence_rule`)**:
   - 외부 발송·알림은 생략한다.
   - `live/latest-status.md`의 본문은 유지하되 `최종 갱신 시각`·`누적 반영 틱 횟수`·`커버리지 공백`만 현행화한다.
6. 성공적으로 커버한 소스에 대해서만 `last_cutoff` 를 전진시킨다(실패 소스는 cutoff 유지).
7. `scripts/update_contract.py` 로 `watches/mx-family-experience.json` 을 원자적으로 갱신한다(백업 + 권한 유지 + `run_history` append + `coverage_state` 갱신).
8. 종료 전 기계 검증 게이트를 실행한다:
   - `python scripts/verify_citations.py --han --excluded-regex "제외|excluded|/cn/|zh_cn" --verified-json sources/verified.json live/*.md [changelog/YYYY-MM-DD-{daily|weekly}.md]`
   - `python scripts/verify_watch_contract.py watches/mx-family-experience.json --registry sources/registry.yaml`

규칙: 모든 사실 주장에 1차 소스 URL + 확인 시각. 사실과 기획 의견(시사점·추진 과제)은 섹션으로 분리하고 본문 `[해석]` 태그는 생략(하단 `문서 정보` 주석으로 통합). `정보 미확인 (사유: ...)` 준수. 제외 관할권(CN) 및 보고서 배제 항목(`Samsung Kids`, `SmartThings`) 인용 금지.
출력 언어: ko
```
