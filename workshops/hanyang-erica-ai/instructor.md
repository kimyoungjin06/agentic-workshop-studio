# 강사 리허설과 복구

[공개 Canva 발표자료](https://kimyoungjin06.my.canva.site/erica-ai) · [현장 운영과 검토](field.md) · [시간표와 요청문](README.md) · [분석 기준](lab/wiki/protocol.md)

실습 전환은 [현장 운영표](field.md)의 시각을 따른다. 1부는 이론 20분과 실습 40분이다. 참가자에게 실습서, lab, materials와 선택 과제를 제공한다. 결과표는 참가자가 잔차 판정을 마친 뒤 대조에 쓴다. reference는 강사 전용 예제다. 실제 장비 데이터와 계정 정보는 사용하지 않는다. 수업 전 Python 환경과 CSV 저장을 확인한다.

## 시간 관리와 복구

[참가자 실습실](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/) · [시작 파일](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/start.zip) · [1부 복구본](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/resume.zip)

- 입장 중에는 [실습실 QR](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/qr.png)을 띄우고 정각에 공개 발표자료로 전환한다. 사전 설치가 안 된 참가자는 우선 브라우저로 참여하고, 두 명이 한 대를 함께 쓴다. 현장에서 패키지를 설치하느라 전체 진행을 늦추지 않는다.
- 12:02에 뉴스 중복 조건을 고르고 12:05에 원논문 조사 요청으로 이어 간다. 예약 실행과 딥 리서치 완료를 기다리지 않는다.
- 12:20에 참가자 실습실의 용수철 실험을 연다. 강사 화면에서 기본 실험을 시연하고 필요하면 실습실 QR을 다시 띄운다.
- 12:33 분석에서는 공통 01.csv를 사용한다. 12:45에 그림이 없으면 강사 적합·잔차 결과와 비교한다.
- 12:53 저장을 실행한다. 12:58까지 실패하면 새 폴더에 복구본을 준비한다. 원본을 덮어쓰지 않는다. 13:00–13:05 휴식을 보장한다.
- 인터넷이 끊기면 미리 푼 실습 자료에서 receipts.html, design.html, map.html, rag.html을 연다. Atlas는 네트워크가 필요하다. 에이전트가 오프라인이면 검산 코드와 요약표로 이어 간다.
- 13:24에 /goal이 없으면 본문만 입력한다. 13:34에 [두 잔차 화면](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/residuals.html)을 보여 준다. 참가자가 근거를 적은 뒤에는 2부 결과 패키지의 판정표를 연다. [2부 결과 패키지](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/results.zip)는 사전 다운로드한다.

## 시연 순서

- 수업 후 선택 활동으로 materials/receipts.html을 연다. A와 B의 R-103 중복 후보를 표시하고 60,000원을 임시 입력한다. 이 페이지에는 외부 전송 기능이 없다.
- 수업 후 선택 활동으로 materials/design.html을 연다. 화면 1은 C, 2는 A, 3은 B다. 모두 0.30에서 0.60 s⁻¹로 올리면 반감기가 2.31초에서 1.16초로 줄어든다. C와 B에는 두 배 버튼이 있고 A는 직접 조절한다. C만 감쇠율 0과 CSV 저장을 지원한다. 세 독립 세션에서 조건별로 한 번씩 만든 예시로 비교한다.
- 12:28 [사전 응답](materials/ab.md)을 비교하고, 12:33 참가자는 lab에서 통합 요청 하나를 보낸다. 12:45에 두 번째 파일로 넘어간다.
- 13:05 새 대화에서 인계 확인, 13:10 스킬, 13:17 RAG, 13:24 일괄 분석, 13:39 모형 비교, 13:45 교보재 시연, 13:50 팀 사례와 동료 검토, 13:55 질의응답으로 진행한다.

## 1부 복구

참가자가 작업한 폴더는 그대로 둔다. 배포본의 lab을 새 위치에 복사한다. reference/lab/scripts/analyze.py와 reference/lab/runs/part1/spec.md를 같은 상대 경로에 복사한다. 복사본 lab에서 아래를 실행한다.

```sh
python -m pip install -r requirements.txt
python tools/session.py second
python scripts/analyze.py data/01.csv
python scripts/analyze.py data/02.csv
python tools/session.py save
```

01과 02는 같은 관측이다. 감쇠율 0.299895 s⁻¹, 진동수 1.250035 Hz 부근인지 대조한다. 참가자가 받은 spring.csv는 다른 실험이므로 이 수치로 채점하지 않는다. 01의 계수로 교보재를 구성할 때 양의 감쇠율을 두 배로 만들면 반감기는 2.31초에서 1.16초로 바뀐다. 주기를 고정하는 모형이라는 가정을 짚는다.

## 2부 복구

강사 복구 시에는 앞서 쓴 lab 폴더에서 새 대화를 연다. 참가자가 스킬을 만들지 못한 경우 reference/lab/.agents/skills/analyze-oscillation을 lab/.agents/skills/ 아래에 복사한다. reference/lab/scripts의 batch.py와 compare.py를 scripts/에 복사한다. 두 파일은 강사용 analyze.py의 함수 규격을 사용한다.

```sh
python tools/session.py check
python tools/session.py next
python scripts/batch.py
python tools/session.py audit
python scripts/compare.py
```

03과 06은 통과, 04와 07은 검토, 05는 추정값을 비운 채 보류한다. [검증한 예시 표](reference/summary.csv)와 대조한다. 06의 예측 RMSE는 일정 1.80107, 역수 0.52724, 지수 0.04002 mm다. audit는 파일, 해시, 코드와 스킬 존재, 추정값 대조를 검사한다. 실행 자체를 증명하지는 않는다. 잔차에 이런 패턴이 생긴 이유는 연구자가 직접 판단한다.

## 시연 범위와 출처

- [Ouroboros](https://github.com/Q00/ouroboros), [Hermes Agent](https://github.com/NousResearch/hermes-agent), [OpenClaw](https://github.com/openclaw/openclaw)는 비교 토론만 한다.
- map.html은 실습 위키 3개 문서의 정적 지도다. rag.html은 문자 조각의 일치도를 활용한 검색 실습이다. 답변 생성은 인용문을 복사해 에이전트에 요청한다. 문서 안에 없는 제조사는 미확인으로 두고, 검증된 내용만 wiki에 반영한다.
- [Atlas](https://github.com/papapitufo/atlas)의 예시 지도에는 별도 [MIT 고지](materials/Atlas-LICENSE.txt)가 적용된다. 선별된 예시 구조이며 참가자 폴더를 실시간 분석하지 않는다.
- [연구 모델](https://github.com/kimyoungjin06/agentic-research-lab/tree/0fb1ec8f7e20407f1c00a00e46ce5175b5ebe67ee0f7ca1806b37696905f71cb) · [웹 교보재](https://github.com/kimyoungjin06/agentic-visualization-lab/tree/48112080909e4ba5a525218270b2fdd11cf1aa16b4cf2c6c1ae1db4777586b2b). 웹 화면과 강사용 코드의 결과물은 별도로 관리한다.

## 잔차 판정에서 확인할 반례

기존 결과표 설명 중 30초를 사용한다. 화면에 04.csv의 REVIEW 판정만 남기고 ‘시간 단위 미상’이라는 사유를 가정한다. 참가자가 원자료 첫 행과 잔차에서 사유를 검증하도록 한다.

1. time_s는 초 단위다. 시간 단위 누락은 05번의 보류 사유다.
2. 04번은 최대 절대 잔차 5.913 mm로 실습 기준 1 mm를 초과한다.
3. audit는 지침 번호와 검토 사유의 수치 일치를 검사한다. 문장이 관측과 일치하는지는 연구자가 대조한다.

[다른 쪽의 반론과 판단 근거](https://github.com/kimyoungjin06/agentic-workshop-studio/blob/7606011/workshops/hanyang-erica-ai/review61.md#비판-검토--자체-검토)도 참조한다.

## 독립 검토 후 현장 보완

- A/B 시연에서는 사전 응답으로 요청의 차이를 확인한다.
- 용수철 기록 단계에서는 lab에 runs/live 폴더를 만든 후 복사한다. CSV를 저장하지 못한 경우 data/01.csv만 검사한다.
- 13:05 인계 확인에 앞서 1부 작업을 못 마친 참가자는 실습실의 복구본을 별도 폴더에 풀고 그 안의 lab을 연다. check가 통과해도 HANDOFF.md와 두 보고서, PDF를 직접 대조한다.
- 일괄 분석에서 시간 단위 미상은 보류한다. 그 외에는 최대 절대 잔차 1 mm, 결측률 1%, 잔차 RMS 0.15 mm 중 하나라도 초과하면 검토한다. 이번 합성 실습의 기준이다. 판정표 공개 전에 04와 07의 근거를 적는다.
- 잔차 검토 단계에서는 파일별 그래프를 열어 잔차를 확대한다. 보류 외 추정값과 출력 파일, runs/part2/progress.md를 직접 확인한다. 초기 검사 한계는 [독립 검토 기록](https://github.com/kimyoungjin06/agentic-workshop-studio/blob/7606011/workshops/hanyang-erica-ai/review61.md#독립-검토--1차)에 있다.

## 수정본 운영 기준

1. 이전 실습 폴더와 섞지 않는다. 새 실습본은 시작 시 lab 안에서 `python tools/session.py prepare`를 실행한다. 개인 CSV가 없어도 공통 01로 진행한다.
2. 실습실 준비 영역의 ‘12:33 · 본 분석 요청문’에서 복사해 새 대화로 통합 요청만 보낸다. 13:05에 check 후 인계서로 마지막 검증과 다음 작업을 복원한다.
3. 잔차 화면에서 04와 07의 판정 근거를 각각 먼저 기록한다. 결과가 공개되면 최대 절대 잔차와 RMS를 둘 다 대조한다. 04는 5.913과 0.302 mm, 07은 2.292와 1.034 mm다. 04의 한 점 제외 시 감쇠율 변화는 −0.00149 s⁻¹이다.
4. 자동 검사가 사유의 참뜻을 확인해 주지는 않는다. 오답 시연은 설명으로 진행한다. 04와 07 모두 A2와 A4를 초과한다. 절대 잔차 1 mm 초과는 각각 1점과 151점이다. 이제 지침 번호와 수치가 빠진 사유는 검사에서 거부한다.
5. 신뢰할 수 있는 분석과 배치 코드를 검토한 뒤 lab에서 `python tools/replay.py --trusted`로 새 출력 폴더에서 재실행할 수 있다. 임시 복사본은 보안 격리를 제공하지 않는다.

## 연구팀과 독립 검토

- 팀 사례 30초. 여러 에이전트를 쓰는 방식 중 작업 목록과 메시지를 공유하는 팀의 예를 소개한다. 세 저장소에서 연구, 교보재, 강의 제작의 역할을 짚는다.
- 추가 45초. 로그 봉우리 검산은 적합한 평형점을 재사용한다. [과제](teams.md)의 검산자는 원자료만 받아 별도로 추정한다. 같은 데이터로 측정 편향까지 확인할 수는 없다.
- 독립 검토 사례 45초. [실제 검토 기록](https://github.com/kimyoungjin06/agentic-workshop-studio/blob/7606011/workshops/hanyang-erica-ai/review61.md)의 오류값 999가 기존 검사를 통과한 과정을 설명한다. 현재 audit은 원자료로 다시 적합한다. 허용 오차는 합성 자료 전용이다. 새 연구에는 독립된 물리적 근거가 필요하다.
- 이어서 3분간 동료 검토. 지연되면 진행자가 한 사례로 시범을 보인다. 질의응답 4분과 과제 안내 30초, 맺음말 30초로 마친다. QR이 안 보이면 실습실의 강의 후 메뉴나 압축 파일의 teams.md를 연다. 팀 실행은 강의 후 선택 과제다.

### 강사용 과제 검산 기록

배포한 01.csv에서 전체 적합은 0.299895 s⁻¹이다. SciPy find_peaks로 위치와 부호를 반전한 위치에서 각각 돌출도 0.5 mm를 적용하면 봉우리 9개, 골 10개다. 검산 B의 평형점은 0.372315 mm, 감쇠율은 0.295484 s⁻¹이다. 마지막 봉우리를 빼고 평형점부터 다시 구하면 0.295281 s⁻¹이다.

두 방법의 차이 0.004411 s⁻¹가 조건 변경에 따른 변동보다 크므로 재검토한다. 골의 보간과 평형점 근사가 미치는 영향을 살핀다. 첫 두 봉우리의 높이가 0.8초 뒤 약 78% 남으므로 999 s⁻¹라는 오류값을 기각할 수 있다.
