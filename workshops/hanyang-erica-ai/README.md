# AI 연구 조교를 만드는 법
 
강의에서는 lab 폴더와 materials 폴더를 함께 사용합니다.

한양대학교 ERICA AI 이니셔티브 세미나 · 참가자 실습서

두 시간 동안 같은 lab 폴더에서 작업한다. **Codex 프로젝트는 lab만 열고 이 안내서는 옆에 띄운다.** 자료를 펼쳐 볼 때는 materials 폴더를 사용한다. 아래 코드 블록은 에이전트에게 한 번에 하나씩 보내면 된다. 명령을 직접 실행해도 된다.

## 수업 전

Python 3.11 또는 3.12, 프로젝트 파일과 터미널을 쓸 수 있는 Codex 환경을 준비한다. 압축을 전부 풀고 lab에서 다음 작업을 요청한다.

```text
현재 위치에 AGENTS.md, tools/session.py, data/01.csv가 있는지 확인해줘.
이 프로젝트에서 사용할 Python 환경에 python -m pip install -r requirements.txt를 실행하고 numpy, scipy, matplotlib을 불러올 수 있는지 확인해줘.
이후 명령에서도 같은 환경을 사용해줘.
```

## 1부 · 첫 번째 대화

### 12:00–12:10 연구와 교육에서 쓰는 하네스

[OpenMAIC](https://github.com/THU-MAIC/OpenMAIC)의 역할 분담과 연구실의 파일 검토를 비교한다. [ReAct](https://arxiv.org/abs/2210.03629)의 행동과 관찰, [SWE-agent](https://arxiv.org/abs/2405.15793)의 파일 조작 인터페이스를 연결한다. 오늘 설계할 하네스에는 입력, 지침, 실행 도구, 검사, 인계 기록이 포함된다.

### 12:10–12:20 같은 모델, 같은 입력, 다른 요청

두 새 대화에 같은 01.csv를 첨부한다. 파일 쓰기 없이 답변만 비교한다.

> A. 이 데이터를 분석해 줘.

> B. 감쇠율과 진동수를 추정해 줘. 원본을 보존하고 단위가 없으면 추정을 보류해 줘. 잔차를 그리고 재실행 코드를 제시해 줘.

단위, 잔차, 재실행 코드, 중단 기준이 실제로 있는지 각각 표시한다. 차이가 없을 수도 있다. 같은 모델과 B를 유지한 채 연구실 지침을 추가했을 때 어떤 검사와 기록이 더 생기는지 확인한다.

### 12:20–12:30 요철을 지난 자동차는 몇 번 흔들릴까?

[용수철 실험](https://kimyoungjin06.github.io/agentic-visualization-lab/)에서 자유 진동, 질량 1 kg, 강성 64 N/m, 감쇠 0.6 N·s/m로 설정한다. 공기저항과 측정 잡음을 끄고 추를 당겨 놓는다. 8초 뒤 CSV를 받아 lab/runs/live/spring.csv로 복사한다. 다시 같은 조건에서 공기저항만 켜 보고, 다음에는 저항을 끄고 잡음만 바꾼다. 저항은 운동에, 측정 잡음은 관측에 작용한다.

> runs/live/spring.csv와 data/01.csv의 열, 행 수, 시간 간격, 단위를 먼저 검사해 줘. 원본을 유지하고 모르는 단위는 묻고 기다려 줘. 측정 시작과 끝을 포함하면 50 Hz에서 8초 동안 몇 점인지 검산해 줘.

직접 받은 파일은 독립 실험이다. 공통 파일을 덮어쓰지 않는다. 실험이 막히면 01만 사용한다.

### 12:30–12:39 모델 적용
```text
runs/live/spring.csv가 있으면 01과 같은 코드로 분석해 outputs/spring/에 별도로 저장해 줘. 01과 주파수가 같은지 가정하지 마.
이번 분석의 목적, 가정, 단위와 완료 기준을 runs/part1/spec.md에 작성하고 실행해줘.
모델은 x=A exp(−γt) cos(2πft+φ)+C야. t는 초, x는 mm로 통일해. time_s와 time_ms 헤더를 구분해. FFT로 초기 f를 잡고 비선형 최소제곱법으로 적합해줘.
scripts/analyze.py에 재사용할 로딩 함수와 적합 함수를 만들고 import 시 분석이 자동 실행되지 않게 해줘.
python scripts/analyze.py data/01.csv 형태로 실행해줘. 입력 파일명에서 확장자를 뺀 번호별로 outputs/01/ 같은 폴더에 저장해줘.
① parameters.csv는 gamma_s_inv,f_hz 열을 포함한 한 행의 추정값 표야. 소수점 아래 9자리 이상을 보존해줘.
② figure.png와 figure.pdf에 측정값, 적합 곡선, 포락선과 잔차를 그려줘.
③ report.md에 파라미터 단위, 불확도와 한계를 기록해줘. 원본 데이터는 보존해줘.
```

$$
x(t)=C+A e^{-\gamma t}\cos(2\pi f t+\phi)
$$

### 12:39–12:45 독립 검증
```text
평형점을 고려해 양의 진폭 피크들을 고르고 진폭 로그의 기울기로 감쇠율을 다시 추정해줘. 피크 간 시간으로 진동수도 확인해줘. 적합값과 차이가 난 이유를 report.md에 써줘. 초기 추정값을 바꿔 안정성을 확인하고 잔차에 남은 패턴을 검토해줘. 이 검증도 analyze.py에서 재실행되게 해줘.
```

$$
\gamma = \frac{\ln(h_1/h_2)}{t_2-t_1}
$$

여기서 h는 평형점에서 잰 양의 봉우리 높이다.

### 12:45–12:55 두 번째 파일
```text
python tools/session.py second로 02.csv를 추가해. 같은 코드로 01과 02를 각각 실행하고 헤더와 단위 환산을 비교해줘. 두 파일의 γ 차이와 f 차이가 각각 0.000001 s⁻¹, 0.000001 Hz 미만인지 확인해. 실패하면 코드의 단위 처리부터 검토해줘.
```

### 12:55–13:00 인계
```text
python tools/session.py save를 실행해줘. 누락된 파일이나 잘못된 열이 있으면 분석 코드를 수정하고 두 파일을 다시 실행해줘. 저장에 성공하면 HANDOFF.md를 보여줘. 다음 분석은 새 대화에서 시작할게.
```

HANDOFF.md와 runs/part1/manifest.json을 확인한다. 이어서 **같은 lab 폴더에서 새 대화**를 연다. 새 작업공간으로 전환할 때는 숨김 폴더를 포함한 lab 전체를 복사한다. 독립된 클라우드 작업에서는 새 세션이 해당 파일을 볼 수 있도록 작업 폴더 전체를 가져온다. 결과가 준비되지 않았다면 강사가 제공한 1부 복구본을 별도 위치에 풀어 사용한다.

## 2부 · 새 대화

### 13:00–13:05 인계 확인
```text
HANDOFF.md와 AGENTS.md를 읽고 python tools/session.py check를 실행해줘. 1부의 분석 코드, 원자료, 추정값과 검증 결과를 실제 파일에서 확인해줘. 각 근거 파일의 경로와 아직 판단해야 할 사항을 설명해줘. 추가 분석은 잠시 기다려줘.
```

문제가 있으면 이전 대화의 작업 폴더를 다시 연다. 파일 변경이 감지되면 원래 인계본과 대조한다. 해시 비교는 저장 이후의 변경을 검사하며, 물리적 타당성은 별도로 검토한다.

### 13:05–13:15 규칙과 Skill

Ouroboros의 목표 구체화, Hermes Agent의 절차 재사용, OpenClaw의 접근 범위를 비교한다. 설치는 필요 없다.

```text
1부 명세와 코드에서 반복 가능한 분석 절차를 추출해줘. AGENTS.md에 단위 누락 시 해당 파일만 보류하는 원칙과 원본 해시 확인 규칙을 반영해.
.agents/skills/analyze-oscillation/SKILL.md를 작성해줘. YAML 머리말에 name과 description을 넣고, 본문에는 기존 함수를 재사용하는 방법, 입력 형식, wiki/protocol.md 기준, 오류 처리, 잔차 검증과 산출물 경로를 써줘. 이전 실험의 추정값은 새 실험의 정답으로 쓰지 마.
```

### 13:15–13:25 위키와 RAG
[실습용 위키 지도](materials/map.html)에서 규칙과 기록을 오가며 A1을 찾는다. 강사 시연은 lab에서 `npx --yes openwiki@0.9.0 visualize wiki`를 실행한다. 인터넷 연결과 Node.js 22.22 이상이 필요하다. 참가자는 wiki/protocol.md를 직접 읽어도 된다.

materials/rag.html을 열어 검색 수를 1개와 2개로 바꾼다. 두 번째 질문의 근거를 비교한다. 복사한 요청문은 별도 대화에 붙여 넣는다. 장비 제조사를 묻고 인용문이 답변을 뒷받침하는지 확인한다. 작업 중인 2부 대화로 돌아온다.

### 13:25–13:40 목표 실행
Codex CLI의 /goal을 사용할 수 있으면 한 줄 전체를 입력한다. 일반 대화에서는 /goal 뒤의 본문을 입력한다.

```text
/goal HANDOFF.md, AGENTS.md, .agents/skills/analyze-oscillation/SKILL.md와 wiki/protocol.md를 읽어. python tools/session.py next로 03~07을 추가하고 이 다섯 파일을 분석해줘. 기존 scripts/analyze.py 함수를 재사용해 scripts/batch.py를 작성하고 실행해. 파일별로 예외를 격리하고 단위 미상은 추정값을 비운 채 보류해. 유효한 파일의 적합과 잔차를 outputs/번호/에 저장하고 이상치 민감도와 잔차 패턴을 비교해. outputs/summary.csv에 file,status,gamma_s_inv,f_hz,reason 열을 두고 03.csv 같은 파일명과 OK, REVIEW, HOLD 중 하나를 기록해. runs/part2/progress.md에 진행과 근거를 남겨. python tools/session.py audit를 실행하고 문제를 수정해 다시 검사해. 같은 원인으로 두 번 실패하면 남은 문제를 보고해. 검증한 재사용 지식만 근거와 함께 wiki에 기록해. 5개 상태와 판정 근거, 연구자에게 물어볼 질문을 보고하고 종료해.
```

실행 중에는 materials/atlas.html에서 예시 연구 프로젝트의 물리 실험과 감쇠진동을 더블클릭한다. 지도는 강사 예시이며 인터넷 연결이 필요하다. 본인 코드와 파일 구성을 비교한다. CLI에서는 /goal로 목표 확인, /goal pause와 /goal resume으로 일시 정지와 재개를 시연한다.

### 13:40–13:45 모델 선택

> data/06.csv의 처음 5초만 학습에 쓰고 진폭이 일정한 모델, 역수형 A/(1+kt), 지수형 모델을 각각 적합해 줘. 나머지 3초에서 RMSE를 mm로 비교해 줘.

[Guimerà 연구팀의 사례](https://doi.org/10.1126/sciadv.aav6971)는 식 자체를 탐색한다. 여기서는 세 후보에 한정한다.

### 13:45–13:50 수업용 교보재
```text
outputs/01/parameters.csv를 읽고 1부 분석 모델을 사용해 teaching/index.html을 만들어줘. 평형점 기준 변위와 포락선을 표시하고 진폭, 감쇠율, 감쇠된 진동수 슬라이더와 초기화 기능을 넣어줘. 진동수를 고정한 채 감쇠율을 두 배로 바꾸면 주기와 진폭 반감기가 어떻게 되는지 학생이 먼저 예측하게 해줘. γ=0인 경우까지 검증해줘.
```

$$
t_{1/2}=\frac{\ln 2}{\gamma}, \qquad T=\frac{1}{f}
$$

γ가 양수일 때의 관계다. [GitHub Pages에서 비교](https://kimyoungjin06.github.io/agentic-visualization-lab/fit/)한다. 주파수 고정은 이 비교의 가정이다.

### 13:50–14:00 질의응답
자기 연구실에서 반복하는 업무 하나를 정하고 다음 세션에 남길 파일과 검증 기준을 적는다.
