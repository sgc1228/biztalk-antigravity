# Swagger UI `POST /api/convert` 자동 테스트 결과 보고서

## 1. 테스트 개요

| 항목 | 내용 |
| :--- | :--- |
| **테스트 일시** | 2026-12-04 17:35 ~ 17:37 (KST) |
| **테스트 대상** | `http://localhost:8000/docs` (FastAPI Swagger UI) — `POST /api/convert` |
| **테스트 도구** | Playwright MCP (Headless Chromium) |
| **공통 입력 원문** | `내일까지 보고서 제출 어려울 것 같음` |
| **테스트 대상 코드** | `boss`, `colleague`, `client`, `team` (4종 전체) |
| **콘솔 오류** | 0건 |
| **종합 결과** | **4 / 4 통과 (ALL PASS)** |

---

## 2. `target_audience`별 테스트 결과 요약

| target_audience | 대상 | 기대 톤 | HTTP 상태 | 응답 스키마 | 변환 결과 (`converted_text`) | 판정 |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| `boss` | 상사 / 임원 | 격식 있는 경어체, 공손하고 간결하게 | `200` | 일치 | 내일까지 보고서 제출이 어려울 것 같습니다. | **통과** |
| `colleague` | 타팀 동료 | 정중하되 협조적인 업무 어조 | `200` | 일치 | 안녕하세요, OOO 님. 당초 말씀하셨던 내일 보고서 제출이 다소 어려울 것 같습니다. 팀원분들께 미리 공유드리오니 참고 부탁드립니다. 가능하시면 최종 예정 일정도 함께 알려주시면 업무 조율하는 데 큰 도움이 되겠습니다. 감사합니다. | **통과** |
| `client` | 고객 / 외부 | 친절하고 신뢰감을 주는 서비스 어조 | `200` | 일치 | 안녕하세요. 금일 중으로 마무리하여 내일 제출 예정이었던 보고서와 관련하여, 부득이한 사정으로 인해 내일까지 제출이 어려울 것 같습니다. 불편을 드려 죄송하며, 최대한 신속하게 완성하여 다시 공유드릴 수 있도록 하겠습니다. 양해 부탁드립니다. 감사합니다. | **통과** |
| `team` | 팀 내 동료 | 간결하고 실무적인 어조 | `200` | 일치 | 내일까지 보고서 제출이 어려울 것 같습니다. | **통과** |

---

## 3. 상세 테스트 결과

### 3-1. `boss` (상사 / 임원)

- **요청 본문**
  ```json
  {
    "text": "내일까지 보고서 제출 어려울 것 같음",
    "target_audience": "boss"
  }
  ```
- **응답 상태**: `200 OK` (`content-type: application/json`, `access-control-allow-origin: *`, `content-length: 175`)
- **응답 본문**
  ```json
  {
    "converted_text": "내일까지 보고서 제출이 어려울 것 같습니다.",
    "target_audience": "boss",
    "original_text": "내일까지 보고서 제출 어려울 것 같음"
  }
  ```
- **스크린샷**: ![boss 테스트 결과](./post_convert_boss-2026-12-04T08-36-06-023Z.png)

---

### 3-2. `colleague` (타팀 동료)

- **요청 본문**
  ```json
  {
    "text": "내일까지 보고서 제출 어려울 것 같음",
    "target_audience": "colleague"
  }
  ```
- **응답 상태**: `200 OK` (`content-type: application/json`, `access-control-allow-origin: *`, `content-length: 434`)
- **응답 본문**
  ```json
  {
    "converted_text": "안녕하세요, OOO 님. 당초 말씀하셨던 내일 보고서 제출이 다소 어려울 것 같습니다. 팀원분들께 미리 공유드리오니 참고 부탁드립니다. 가능하시면 최종 예정 일정도 함께 알려주시면 업무 조율하는 데 큰 도움이 되겠습니다. 감사합니다.",
    "target_audience": "colleague",
    "original_text": "내일까지 보고서 제출 어려울 것 같음"
  }
  ```
- **스크린샷**: ![colleague 테스트 결과](./post_convert_colleague-2026-12-04T08-36-38-129Z.png)

---

### 3-3. `client` (고객 / 외부)

- **요청 본문**
  ```json
  {
    "text": "내일까지 보고서 제출 어려울 것 같음",
    "target_audience": "client"
  }
  ```
- **응답 상태**: `200 OK` (`content-type: application/json`, `access-control-allow-origin: *`, `content-length: 469`)
- **응답 본문**
  ```json
  {
    "converted_text": "안녕하세요. 금일 중으로 마무리하여 내일 제출 예정이었던 보고서와 관련하여, 부득이한 사정으로 인해 내일까지 제출이 어려울 것 같습니다. 불편을 드려 죄송하며, 최대한 신속하게 완성하여 다시 공유드릴 수 있도록 하겠습니다. 양해 부탁드립니다. 감사합니다.",
    "target_audience": "client",
    "original_text": "내일까지 보고서 제출 어려울 것 같음"
  }
  ```
- **스크린샷**: ![client 테스트 결과](./post_convert_client-2026-12-04T08-37-06-280Z.png)

---

### 3-4. `team` (팀 내 동료)

- **요청 본문**
  ```json
  {
    "text": "내일까지 보고서 제출 어려울 것 같음",
    "target_audience": "team"
  }
  ```
- **응답 상태**: `200 OK` (`content-type: application/json`, `access-control-allow-origin: *`, `content-length: 175`)
- **응답 본문**
  ```json
  {
    "converted_text": "내일까지 보고서 제출이 어려울 것 같습니다.",
    "target_audience": "team",
    "original_text": "내일까지 보고서 제출 어려울 것 같음"
  }
  ```
- **스크린샷**: ![team 테스트 결과](./post_convert_team-2026-12-04T08-37-39-043Z.png)

---

## 4. 검증 요약 및 참고 사항

- **API 계약 준수**: 4개 `target_audience` 모두 HTTP `200 OK`를 반환했으며 `converted_text`, `target_audience`, `original_text` 필드와 CORS 헤더(`access-control-allow-origin: *`)가 정상 응답되었습니다.
- **변환 톤 관찰 메모 (참고)**:
  - `client`는 사과 및 신속 공유 안내를 포함한 정중한 서비스 어조로, `colleague`는 인사와 업무 조율 문장을 포함한 협조적 어조로 변환되었습니다.
  - 짧은 원문(`내일까지 보고서 제출 어려울 것 같음`) 기준 `boss`와 `team`은 모두 간결한 합쇼체 단일 문장으로 동일하게 출력되었습니다.
  - `colleague` 응답에는 `"가능하시면 최종 예정 일정도 함께 알려주시면"`처럼 보고서 제출 주체가 상대방인 것처럼 해석된 문장이 일부 포함되어 있어, 추후 프롬프트 튜닝 시 참고할 수 있습니다.
