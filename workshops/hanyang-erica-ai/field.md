# ERICA 현장판 운영과 검증

[공개 Canva 발표자료](https://kimyoungjin06.my.canva.site/erica-ai) · [실습실](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/) · [강사 진행](instructor.md) · [실제 A/B 응답](materials/ab.md) · [심화 과제](teams.md)

**교수의 하루에서 고른 반복 업무를 데이터, 권한, 검증 근거와 중단 조건을 갖춘 요청으로 바꾼다.** 강사가 장별 소요 시간을 조절하며 선택 활동은 자료에 남긴다.

| 구간 | 수강생이 직접 확인하는 것 | 지연 시 합류 방법 |
|---|---|---|
| 12:00–12:20 | 반복 업무 선택, 도구와 접근 권한 | 뉴스 선별 규칙과 강의 개정 사례를 대조 |
| 12:20–12:28 | 기본 조건 8초, 401점 | 개인 파일 없이 공통 01 사용 |
| 12:28–12:33 | A/B의 공통점과 차이 | 저장한 응답으로 비교 |
| 12:33–12:45 | 본 분석 요청문 복사, 표·곡선·잔차 | 강사의 적합·잔차 결과와 비교 |
| 12:45–12:53 | 초와 밀리초 재분석 | 같은 관측값의 단위 변환 확인 |
| 12:53–13:00 | save와 인계서 | 12:58부터 별도 폴더에 복구본 준비 |
| 13:00–13:05 | 휴식 | 13:05 재개 |
| 13:05–13:17 | check와 분석 스킬 | 미설치자는 인계서와 강사 화면 대조 |
| 13:17–13:24 | 인용과 근거 없는 질문 | 로컬 HTML 시연 |
| 13:24–13:39 | 다섯 파일 분석, 개인 업무 요청 초안 | 13:34 [잔차 화면](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/residuals.html) → 근거 작성 → [판정 후 결과 ZIP](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/results.zip) |
| 13:39–13:50 | 같은 실험의 마지막 3초와 진폭 반감기 예측 | 모형 선택·교보재 제작은 강사 시연 |
| 13:50–13:55 | 팀 사례 2분과 요청 교환 3분 | 짝과 승인 주체 및 보류 기준 확인 |
| 13:55–14:00 | 질의응답 4분, 과제 30초, 맺음말 30초 | QR 및 teams.md |

## 제작용 요청

```text
지정한 Canva 원본의 고정 요소, 1부 이론 20분과 실습 40분을 유지해 주세요.
공통 분석은 01.csv, 직접 저장한 spring.csv는 별도 조건입니다. 같은 lab에서 1부를 저장하고
2부에는 새 대화로 복원하세요. 강사 시연과 선택 활동은 노트와 실습서에 표시하세요.
두 잔차를 강조 표시 없이 먼저 보여 주세요. 참가자가 근거를 적은 뒤 판정을 공개하세요.
13시 휴식과 마지막 질의응답을 확보하고 전체 시간을 검증하세요. 분량 변경은 강사가 결정합니다.
```

[전체 제작 요청문](../../.agents/skills/lecture-emphasis/prompt.md) · [연구 분석](https://github.com/kimyoungjin06/agentic-research-lab/blob/main/.agents/skills/model-fitting/prompt.md) · [교보재](https://github.com/kimyoungjin06/agentic-visualization-lab/blob/main/.agents/skills/interactive-simulation/prompt.md)

## 발표 전 확인

- 기본 용수철 조건은 1 kg, 64 N/m, 0.6 N·s/m, 초기 변위 8 mm, 센서 잡음 0 mm다. 최대 항력 차이는 50 Hz 기록에서 10.84 µm, 내부 적분 격자에서 10.87 µm다.
- 브라우저에서 참가자 링크와 요청 복사를 확인한다. 시작·복구 ZIP은 별도 위치에 풀고, 결과 ZIP은 잔차 판정을 마친 뒤 대조 자료로 사용한다.
- 강의 시간은 운영 계획이다. 실제 네트워크, 설치, 발표 및 조작 시간은 현장에서 확인한다. [이전 리허설 기록](../../archive/README.md)
