# 강사 리허설과 복구

[발표 61장](slides61.md) · [검토 결과](review61.md) · [시간표와 요청문](README.md) · [분석 기준](lab/wiki/protocol.md)

1–38쪽이 1부, 39–61쪽이 2부다. 1부는 이론 20분과 실습 40분이다. 참가자에게 lab, materials, README.md를 제공한다. reference는 강사 전용 예제다. 실제 장비 데이터와 계정 정보는 사용하지 않는다. 수업 전 Python 환경과 CSV 저장을 확인한다.

## 시간 관리와 복구

[참가자 실습실](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/) · [시작 파일](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/start.zip) · [1부 복구본](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/resume.zip)

- 입장 중에는 24쪽 실습실 QR을 띄우고 정각에 1쪽으로 돌아간다. 사전 설치가 안 된 참가자는 우선 브라우저로 참여하고, 두 명이 한 대를 함께 쓴다. 현장에서 패키지를 설치하느라 전체 진행을 늦추지 않는다.
- 12:09에는 학교 포털 대신 모의 입력 화면만 쓴다. 컴퓨터 조작 권한이 없으면 참가자가 중복 근거를 직접 입력한다.
- 12:20까지 이론을 마친다. 시간이 부족하면 3·7·8쪽에서 반복 업무를 짚고 14·16·21·23쪽만 시연한다. 영상은 링크로 제공하고 24쪽의 실습실 QR을 연다.
- 12:30에 CSV 저장이 안 되면 data/01.csv로 계속한다. 12:39까지 분석 코드가 나오지 않으면 아래 복구 절차를 시연한다.
- 12:55에 save가 실패하면 원본과 누락 경로를 먼저 확인한다. 13:00이 되면 복구 ZIP을 새 위치에 풀어 대화를 연다. 같은 lab에서 check가 실패하면 해시가 바뀐 파일을 확인한다. 무작정 save로 덮어쓰지 않는다.
- 인터넷이 끊기면 미리 푼 실습 자료에서 receipts.html, design.html, map.html, rag.html을 연다. Atlas는 네트워크가 필요하다. 에이전트가 오프라인이면 검산 코드와 요약표로 이어 간다.
- 13:25에 /goal이 없으면 뒤의 문장만 입력한다. 13:40까지 끝나지 않으면 reference/summary.csv로 판정을 토론한다. 13:45에는 기존 피팅 화면을 열고 13:50부터는 토론 시간을 지킨다.

## 시연 순서

- 12:09에 materials/receipts.html을 연다. A와 B의 R-103 중복 후보를 표시하고 60,000원을 임시 입력한다. 이 페이지에는 외부 전송 기능이 없다.
- 12:17에 materials/design.html을 연다. 화면 1은 C, 2는 A, 3은 B다. 모두 0.30 → 0.60 s⁻¹에서 2.31 → 1.16초, 0에서는 감소하지 않음으로 표시된다. C에는 두 배와 초기화 버튼이 있다. 320·390·768·1024·1280px에서 확인했다. C와 B는 두 배 버튼이 있고 A는 직접 조절한다. C만 감쇠율 0과 CSV 저장을 지원한다. 세 독립 세션에서 조건별로 한 번씩 만들었다. 스킬의 효과를 일반화하지 않는다.
- 12:30에 01.csv 요청 두 건을 비교한다. 사전 실행본이 없으면 직접 비교하고, 시간 부족 시 아래 강사 코드로 진행한다.
- 13:00에 같은 lab에서 새 대화를 연다. 13:15에는 위키, 13:25에는 5개 파일, 13:40에는 모델 비교, 13:45에는 교보재, 13:50에는 제작 과정과 토론을 진행한다.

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

## 52쪽에서 확인할 반례

기존 결과표 설명 중 30초를 사용한다. 화면에 04.csv의 REVIEW 판정만 남기고 ‘시간 단위 미상’이라는 사유를 가정한다. 참가자가 원자료 첫 행과 잔차에서 사유를 검증하도록 한다.

1. time_s는 초 단위다. 시간 단위 누락은 05번의 보류 사유다.
2. 04번은 최대 절대 잔차 5.913 mm로 실습 기준 1 mm를 초과한다.
3. audit는 지침 번호와 검토 사유의 수치 일치를 검사한다. 문장이 관측과 일치하는지는 연구자가 대조한다.

[다른 쪽의 반론과 판단 근거](review61.md#비판-검토--자체-검토)도 참조한다.

## 독립 검토 후 현장 보완

- 16쪽의 ‘두 배’는 성공률 50%에 해당하는 과제의 길이이며 전문가 수행 시간으로 측정한다.
- 22–23쪽은 화면 1·2·3을 C·A·B에 대응시킨다. 같은 과제에 지침을 달리한 단회 시연이다. 29–31쪽은 같은 모델·파일·도구에서 대화를 따로 연다.
- 24쪽에서는 lab에 runs/live 폴더를 만든 후 복사한다. CSV를 저장하지 못한 경우 data/01.csv만 검사한다.
- 39쪽에서 1부 작업을 못 마친 참가자는 실습실의 복구본을 별도 폴더에 풀고 그 안의 lab을 연다. check가 통과해도 HANDOFF.md와 두 보고서, PDF를 직접 대조한다.
- 50쪽에서 시간 단위 미상은 보류한다. 그 외에는 최대 절대 잔차 1 mm, 결측률 1%, 잔차 RMS 0.15 mm 중 하나라도 초과하면 검토한다. 이번 합성 실습의 기준이다. 52쪽 공개 전에 04와 07의 근거를 적는다.
- 53쪽에서는 파일별 그래프를 열어 잔차를 확대한다. 보류 외 추정값과 출력 파일, runs/part2/progress.md를 직접 확인한다. 초기 검사 한계는 [독립 검토 기록](review61.md#독립-검토--1차)에 있다.

## 수정본 운영 기준

1. 이전 실습 폴더와 섞지 않는다. 새 실습본은 시작 시 lab 안에서 `python tools/session.py prepare`를 실행한다. 개인 CSV가 없어도 공통 01로 진행한다.
2. 33쪽에서는 두 임시 대화를 닫고 새 작업 대화에서 B의 조건과 전체 실행 요청을 함께 보낸다. 39쪽에서 check 후 인계서로 마지막 검증과 다음 작업을 복원한다.
3. 51쪽에서 04와 07의 판정 근거를 각각 먼저 기록한다. 53쪽에서 최대 절대 잔차와 RMS를 둘 다 대조한다. 04는 5.913과 0.302 mm, 07은 2.292와 1.034 mm다. 04의 한 점 제외 시 감쇠율 변화는 −0.00149 s⁻¹이다.
4. 자동 검사가 사유의 참뜻을 확인해 주지는 않는다. 52쪽의 오답 시연은 설명으로 진행한다. 이제 지침 번호와 수치가 빠진 사유는 검사에서 거부한다.
5. 신뢰할 수 있는 분석과 배치 코드를 검토한 뒤 lab에서 `python tools/replay.py --trusted`로 새 출력 폴더에서 재실행할 수 있다. 임시 복사본은 보안 격리를 제공하지 않는다.
