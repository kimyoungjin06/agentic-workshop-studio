# 에이전틱 AI 활용 연구 업무 효율화 사례

한양대학교 ERICA AI 이니셔티브 세미나 · 120분 · [실습서](README.md) · [강사 진행과 복구](https://github.com/kimyoungjin06/agentic-workshop-studio/blob/main/workshops/hanyang-erica-ai/instructor.md) · [심화 과제](teams.md)

발표본의 텍스트와 강조를 보관한다. 사진과 그래프는 발표 화면에서 보고, 실습은 실습서의 전체 요청문으로 진행한다. 47장 구성은 [이전 판](https://github.com/kimyoungjin06/agentic-workshop-studio/blob/main/workshops/hanyang-erica-ai/slides47.md)에서 확인한다.

| 시간 | 쪽 | 진행 |
|---|---|---|
| 12:00–12:05 | 1–10 | 교수의 하루와 위임 범위 |
| 12:05–12:12 | 11–17 | 웹 검색, 시각 입력, 컴퓨터 조작 |
| 12:12–12:20 | 18–23 | 권한, 데이터, 하네스 비교 |
| 12:20–12:28 | 24–28 | 용수철 실험과 CSV |
| 12:28–12:33 | 29–31 | 강사 시연 · A/B 응답 비교 |
| 12:33–12:45 | 32–35 | 직접 실습 · 적합과 잔차 |
| 12:45–12:53 | 36–37 | 초와 밀리초 비교 |
| 12:53–13:00 | 38 | 인계 파일 저장 |
| 13:00–13:05 | 휴식 | 참가자 휴식 |
| 13:05–13:10 | 39–40 | 새 대화와 이력 확인 |
| 13:10–13:17 | 41–43 | 기록과 분석 스킬 |
| 13:17–13:24 | 44–48 | 위키와 RAG |
| 13:24–13:39 | 49–53 | 다섯 파일 분석과 판정 |
| 13:39–13:45 | 54–56 | 예측 오차와 모형 탐색 |
| 13:45–13:50 | 57–58 | 학생용 실험 |
| 13:50–13:55 | 59–62 | 연구팀 사례와 위임 요청문 교환 |
| 13:55–14:00 | 63–64 | 질의응답, 선택 과제와 맺음말 |

## 01 · 에이전틱 AI 활용 연구 업무 효율화 사례

한양대학교 ERICA AI 이니셔티브 세미나

## 02 · Agenda

1부는 에이전트의 활용 사례와 분석 실습, 2부는 연구실의 자동화 실습이다. 같은 폴더에서 세션 인계, Skill, RAG, /goal, 독립 검토까지 이어간다.

## 03 · 교수의 하루

- 출근 직후
- 메일 확인과 면담 일정 조율
- 오전
- 강의 자료 수정과 수업
- 점심 이후
- 연구과제 정정 공고 검토
- 오후
- 실험 데이터 정리와 그래프 작성
- 랩미팅
- 대학원생 **연구 지도**
- 퇴근 전
- 출장비 정산과 논문 수정

참고 자료　<https://images.unsplash.com/photo-1524178232363-1fb2b075b655> · <https://unsplash.com/license>

## 04 · 지난주에 가장 많은 시간을 쓴 업무

- 그중 **매주 반복하는 일**

## 05 · 교수의 하루에 숨어 있는 반복 업무

- 교수의 하루　/　랩미팅 준비
- 새 측정 파일이 도착할 때마다
- 열 이름과 단위 확인
- 분석 코드 수정 및 실행
- 그래프 축과 범례 수정
- 지난 실험 결과와 대조
- 파일이 바뀔 때마다 **같은 작업**을 반복한다.

참고 자료　<https://images.unsplash.com/photo-1523240795612-9a054b0db644> · <https://unsplash.com/license>

## 06 · 교수의 하루와 시간 배분

- 교수의 하루　/　시간을 쓰는 곳
- 현재 시간을 쓰는 일
- **더 많은 시간을 쓰고 싶은 일**
- 학생 면담 일정 조율
- 학생의 진로 상담
- 지난 학기 강의 자료 수정
- 학생이 어려워한 개념 설명
- 연구과제 정정 공고 대조
- 공동 연구 주제 구상
- 실험 그래프 재작성
- 예상과 다른 결과의 해석
- 랩미팅 회의록 정리
- 다음 실험 설계

## 07 · 교수의 하루와 자동화 범위

- 교수의 하루　/　자동화할 수 있는 단계
- 현재 시간을 쓰는 일
- 더 많은 시간을 쓰고 싶은 일
- **자동화 후보**
- 학생 면담 일정 조율
- 학생의 진로 상담
- 공통 빈 시간 찾기
- 지난 학기 강의 자료 수정
- 학생이 어려워한 개념 설명
- 인용 자료와 링크 확인
- 연구과제 정정 공고 대조
- 공동 연구 주제 구상
- 변경 조항 추출
- 실험 그래프 재작성
- 예상과 다른 결과의 해석
- 단위 환산과 그래프 생성
- 랩미팅 회의록 정리
- 다음 실험 설계
- 미해결 과제 추출

## 08 · 연구에 쓰고 싶은 시간

- 그래프를 다시 그리는
- 시간을 줄이고
- **예상 밖의 결과**를
- 학생과 함께 해석한다.

참고 자료　<https://images.unsplash.com/photo-1532619675605-1ede6c2ed2b0> · <https://unsplash.com/license>

## 09 · 감쇠진동 실험의 역할 분담

- 감쇠진동 실험　/　분석과 해석
- 에이전트의 작업
- 감쇠율 추정과 적합 곡선 작성
- 측정값과 적합값의 차이 계산
- 연구자의 판단
- **잔차에 남은 패턴** 검토
- **추가 실험의 필요성** 판단

## 10 · AI가 할 수 있는 일을 넓힌 네 가지 변화

- 시각 입력
- 영수증에서 날짜와 금액을 읽는다.
- 정보 검색
- 출장비 규정에서 정산 기준을 찾는다.
- 도구 사용
- 승인받은 범위에서 양식에 금액을 입력한다.
- 작업 환경 설계
- 중복을 확인하고 제출 전에 검토를 요청한다.
- 자동화의 조건　/　데이터를 준비하고 접근 권한과 작업 지침을 정한다.

## 11 · WebGPT　/　검색과 출처 확인

- 웹을 읽는 모델
- 검색어 입력과 페이지 탐색
- 답변의 **근거** 수집
- 출처를 포함한 답변 작성
- Nakano et al. (2021)　WebGPT, Fig. 1　·　브라우저 화면과 모델이 읽은 텍스트

참고 자료　<https://arxiv.org/abs/2112.09332>

## 12 · ReAct　/　관찰에 따라 달라지는 다음 행동

- 검색 결과가 부족할 때
- 첫 검색에서 인물 확인
- **인물명**으로 다시 검색
- 두 자료를 대조해 답변
- Yao et al. (2023)　ReAct, Fig. 1　·　질의응답과 가상 환경에서의 행동 비교

참고 자료　<https://arxiv.org/abs/2210.03629>

## 13 · GPT-4　/　이미지를 읽는 모델

- 열전달 문제의 도식
- 발열체와 방열판의 위치
- 열이 흐르는 방향
- 수식에 필요한 **경계 조건**
- OpenAI (2023)　GPT-4 Technical Report, p. 35　·　물리 시험 문제 발췌

참고 자료　<https://arxiv.org/abs/2303.08774>

## 14 · Claude　/　화면을 읽고 조작하는 과정

- **컴퓨터 조작**
- 화면 확인과 도구 실행
- youtu.be/ODaHJzOyVCQ
- **조사 업무**
- 여러 출처를 탐색하는 과정
- youtu.be/jqx18KgIzAE
- Anthropic (2024)　Computer use　·　공식 시연 영상

참고 자료　<https://www.anthropic.com/news/3-5-models-and-computer-use> · <https://youtu.be/ODaHJzOyVCQ> · <https://youtu.be/jqx18KgIzAE>

## 15 · 출장비 정산　/　위임할 수 있는 범위

- 영수증 3장, 승인번호 2개
- 같은 승인번호를 찾아
- 거래 내역을 대조한 뒤
- **검토용 금액**까지만 입력
- Manus 등 범용 에이전트에 위임할 때도 최종 제출은 담당자가 승인한다.

참고 자료　<https://manus.im/> · <https://kimyoungjin06.github.io/agentic-visualization-lab/erica/receipts.html>

## 16 · AI의 과제 수행 능력　/　성공 확률 50%

- 전문가의 작업 시간으로 본
- 과제의 길이가
- 약 7개월마다 두 배
- 개발·추론·ML 등 169개 과제
- Kwa et al. (2025)　METR, Fig. 1　·　2019–2025년　·　세로축은 전문가 소요 시간(로그 눈금)

참고 자료　<https://arxiv.org/abs/2503.14499>

## 17 · OpenMAIC　/　연구 자료에서 수업으로

- 천체 운동 수업 사례
- 자료에서 수업 흐름 구성
- 시뮬레이션으로 조건 변경
- **예측**과 **관측값** 비교
- THU-MAIC　·　OpenMAIC 공식 저장소의 수업 화면

참고 자료　<https://github.com/THU-MAIC/OpenMAIC/blob/main/assets/interactive_mode/desktop_interactive.png>

## 18 · 화면 조작과 API 호출의 차이

- 화면 조작
- 입력란을 찾아 작성
- 화면에서 확인
- API 호출
- 명세에 맞춰 전송
- **응답값 검증**
- 화면에서는 입력한 내용을, API에서는 응답값을 확인한다.
- 두 방식 모두 조회 권한과 제출 권한을 구분한다.

## 19 · 같은 숫자와 다른 단위

- 같은 숫자 1000도
- **단위**에 따라 의미가 달라진다.

## 20 · AI-readable에서 AI-ready까지

- 원시 기록
- 1000, 5.4
- 수치만으로 시간 단위
- 판별 불가
- AI-readable
- time_ms, position_mm
- 열 이름에서 단위 확인
- 1000 ms를 1초로 환산
- AI-ready
- 분석과 재현
- 출처와 사용 권한 확인
- 같은 코드로 **결과 검산**
- 열 이름과 단위는 데이터의 의미를 설명한다.
- 분석 재현에 필요한 정보　/　데이터 출처와 버전, 사용 권한, 실행 코드, 검증 절차

## 21 · 같은 모델, 다른 작업 환경

- SWE-bench Lite 문제 해결률　/　GPT-4 Turbo
- 셸 도구만 사용
- 11%
- SWE-agent
- **18%**
- 파일 탐색과 편집 도구를 갖춘 환경에서 해결률이 **7%p** 높았다.
- Yang et al. (2024)　SWE-agent, Table 1　·　두 환경의 평균 실행 비용은 각각 $1.46, $1.67

셸 도구만 사용한 조건은 11%, SWE-agent는 18%다. 차이는 7%p다.

참고 자료　<https://arxiv.org/abs/2405.15793>

## 22 · 같은 과제, 세 가지 제작 조건

- 화면 1
- 화면 2
- 화면 3
- 공통 과제　/　감쇠율을 바꾸며 진폭 반감기를 확인하는 화면 제작
- 각 화면에서 감쇠율을 두 배로 바꾸고, 초기화와 CSV 저장이 가능한지 확인한다.

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/design.html>

## 23 · 조건별 1회 시연　/　조작 방식의 차이

- 화면 1
- C　지침·스킬·예시
- 초기화와 CSV 저장
- 화면 2
- A　기본 요청
- 슬라이더 직접 조절
- 화면 3
- B　설계 지침 추가
- 두 배 버튼
- C에는 예시 화면도 제공했다. 한 번의 비교로 스킬의 효과만 따로 판단하기는 어렵다.

참고 자료　<https://github.com/nexu-io/open-design>

## 24 · 웹 실험 열기　/　작업 폴더 확인

- QR → ZIP
- 압축 해제 후 Codex에서 lab 열기
- 터미널
- python tools/session.py prepare
- 성공 기준
- runs/live 폴더와 data/01.csv 확인
- 설치 지연 시
- 웹 실험 참여 후 39쪽에서 복구본 사용
- https://kimyoungjin06.github.io/agentic-visualization-lab/erica/

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/>

## 25 · 요철을 지난 자동차의 진동과 감쇠

- 차체 운동의 단순화
- 진동 주기　한 번 왕복하는 시간
- 반감기　진폭이 **절반**이 되는 시간
- Pearson Scott Foresman　·　Wikimedia Commons　·　Public domain

참고 자료　<https://commons.wikimedia.org/wiki/File:Suspension_System_(PSF).png> · <https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1220>

## 26 · 기본 실험　/　용수철의 자유진동

- 기본 실험 → 실험 시작
- 질량 1 kg, 강성 64 N/m
- 감쇠계수 0.6 N·s/m
- 공기저항 끔, 측정 잡음 0 mm
- 공기저항을 꺼도 기본 감쇠는 남는다. 공통 분석에는 모두 01.csv를 사용한다.

$$\gamma=\frac{b}{2m}=\frac{0.6}{2\times 1}=0.30\ \mathrm{s}^{-1}$$

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1220>

## 27 · 공기저항과 측정 잡음의 차이

- 기준 실험
- 공기저항과 측정 잡음을 끄고 8초간 기록
- 공기저항만 추가
- 아래 그래프에서 **변위 차이(µm)** 확인
- 측정 잡음만 추가
- 이론선 주변의 **측정값 분포** 확인
- 매번 기준 조건으로 돌아가 한 번에 한 변수만 변경한다.

## 28 · 50 Hz로 8초간 기록한 401개 관측값

- 공통 분석
- data/01.csv의 열 이름과 단위 확인
- 직접 측정한 경우
- runs/live/spring.csv에 따로 저장해 비교
- 저장이 어려운 경우
- 개인 파일 없이 01.csv만 사용
- 개인 실험과 공통 자료는 측정 조건이 달라 진동수도 다를 수 있다.

## 29 · 강사 시연　/　두 요청의 차이

- 같은 입력
- 합성 데이터 01.csv와 같은 도구 권한
- 서로 다른 요청
- A는 분석만, B는 검증과 재실행까지 요청
- 비교 기준
- 단위 확인, 잔차 그래프, 재실행 코드
- 사전 실행 결과는 실습실에서 확인하고 33쪽부터 lab에서 직접 실행한다.

## 30 · 요청 A　/　분석 대상만 지정

- 이 데이터를 **분석**해 줘.
- 확인 항목　/　단위, 모델의 가정, 재실행 코드

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1228>

## 31 · 요청 B　/　판단 기준까지 지정

- 감쇠율과 진동수를 추정해 줘.
- **원본**을 보존하고 단위가 없으면 추정을 **보류**해 줘.
- **잔차**를 그리고 **재실행 코드**를 제시해 줘.
- 두 답변에서 단위 확인, 잔차 그래프와 재실행 코드를 비교한다.

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1228>

## 32 · 감쇠진동 모형과 진폭 포락선

- 평형점 기준 변위 (mm)
- 시간 (0~8초)
- γ는 **감쇠율**, f는 감쇠된 진동수
- 공통 데이터 01　/　평형점 기준 적합 곡선과 포락선

$$x(t)=C+A e^{-\gamma t}\cos(2\pi ft+\phi)$$

## 33 · 직접 실습　/　Codex 새 대화에 요청문 붙여넣기

- 목표와 입력
- 공통 파일 01.csv의 감쇠율과 진동수를 구한다.
- 제약과 중단
- 원본을 보존하고 시간 단위가 없으면 보류한다.
- 산출물
- 코드와 표, 적합 그림, 보고서를 저장한다.
- 검증
- 잔차를 확인하고 같은 코드로 다시 실행한다.
- 실습실 → 33쪽 본 분석 요청문　/　실행 후 outputs/01/figure.png에서 측정값과 적합 곡선 대조

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1233>

## 34 · 측정값과 적합값의 차이　/　잔차

- 공통 데이터 01
- 감쇠율　**0.299895 s⁻¹**
- 진동수　1.250035 Hz
- 잔차 RMS　**0.038 mm**
- 아래 그래프에서 잔차의 크기와 반복 무늬를 확인한다.

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1233>

## 35 · 두 봉우리를 이용한 감쇠율 검산

- **평형점**에서 측정한 두 봉우리의 높이 비율
- 높이 비율의 자연로그를 두 봉우리 사이의 시간 차로 나눈다.
- 같은 관측값으로 계산한 결과다. 봉우리 선택에 따라 추정값이 얼마나 달라지는지 확인한다.

$$\gamma=\frac{\ln(h_1/h_2)}{t_2-t_1}$$

## 36 · 두 번째 파일　/　같은 실험, 다른 시간 단위

- python tools/session.py **second**
- python scripts/analyze.py data/**02.csv**
- 02.csv는 01.csv의 시간 열을 밀리초로 바꾼 파일이다.

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1245>

## 37 · 단위 환산 후 감쇠율과 진동수 일치

- 01.csv  ·  초
- **0.299895 s⁻¹**
- 1.250035 Hz
- 02.csv  ·  밀리초 환산 후
- **0.299895 s⁻¹**
- 1.250035 Hz
- 동일한 관측 자료의 허용 오차　/　감쇠율 차이 10⁻⁶ s⁻¹ 미만, 진동수 차이 10⁻⁶ Hz 미만

## 38 · 첫 대화를 닫기 전　/　인계 기록 저장

- 저장
- python tools/session.py save
- 확인할 파일
- HANDOFF.md와 두 파일의 그림·PDF·추정값·보고서
- 해시 목록
- runs/part1/manifest.json
- 저장에 성공하면 현재 대화를 닫고 같은 lab 폴더에서 새 대화를 연다.

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1253>

## 39 · 2부　/　새 대화에서 분석 이어가기

- 저장 성공
- 같은 lab 폴더에서 새 대화를 연다.
- 저장 실패
- 새 위치에 복구본을 풀고 그 안의 lab을 연다.
- Python 미설치
- 명령 실행은 생략하고 강사 화면과 인계서를 대조한다.
- 직접 실행하는 두 경로 모두 다음 단계에서 check를 실행한다.

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#help>

## 40 · 인계 확인　/　파일과 기록 대조

- 실행
- python tools/session.py check
- 일치
- HANDOFF.md에서 추정값과 근거 파일 확인
- 불일치
- 분석을 멈추고 변경된 파일과 원인 확인
- 다음 작업과 아직 연구자가 결정할 사항을 한 줄씩 복원한다.

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1305>

## 41 · 연구실 기록　/　다음 실험에 남길 내용

- AGENTS.md
- 원본 보존, 실행 권한, 승인 절차
- runs/와 outputs/
- 이번 실험의 실행 기록과 분석 결과
- wiki/
- **검증한 분석 규칙**, 적용 범위, 출처
- 오늘의 추정값은 실험 기록에, 다음에도 적용할 단위 규칙은 위키에 남긴다.

## 42 · 에이전트별 연구실 적용 사례

- Ouroboros
- 결과를 바꿀 조건을
- **질문**으로 구체화
- Hermes Agent
- 반복해서 쓸 절차를
- **스킬**로 저장
- OpenClaw
- 작업에 필요한 도구와
- **접근 범위 설정**
- 연구실 운영 기준　/　목표 명세, 절차 재사용, 접근 권한

참고 자료　<https://github.com/Q00/ouroboros> · <https://github.com/NousResearch/hermes-agent> · <https://github.com/openclaw/openclaw>

## 43 · 분석 스킬　/　반복할 절차만 기록

- 다음 실험에도 쓸 절차를 1부 코드에서 찾는다.
- 열 이름과 단위를 확인한 뒤 **기존 적합 함수**를 다시 쓴다.
- 단위가 빠진 파일만 **보류**하고 원본 해시를 대조한다.
- 잔차를 검토하는 방법과 결과를 저장할 위치를 적는다.
- 저장 위치　/　.agents/skills/analyze-oscillation/SKILL.md

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1310>

## 44 · 위키에서 찾은 두 가지 기록

- 05.csv의 시간 열은 time
- 지난 실험 일지　초 단위 사용
- 현행 지침 A1　단위 미상 시 **보류**
- 이번 파일의 단위는 미확인
- 실습실 → 위키 지도　/　materials/map.html에서 실험 기록과 현행 지침 비교

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/map.html>

## 45 · RAG를 활용한 분석 근거 검색

- 실험 05
- 시간 단위
- 누락
- time, position_mm
- 위키 검색
- A1
- 시간 단위
- A2
- 이상치 처리
- A3
- 결측값 처리
- wiki/protocol.md
- 연구자의 판단
- **추정 보류**
- 담당자에게 단위 확인
- 나머지 파일은
- 분석 계속
- 검색 결과를 1개에서 2개로 늘려 인용한 근거의 차이를 확인한다.
- 자료에 없는 장비 제조사는 미확인으로 기록한다.

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1317>

## 46 · 검색 결과를 한 개에서 두 개로

- ② 두 규칙 비교
- 상위 1개에서 빠진 규칙 확인
- 상위 두 문단에서 **A2**와 **A3** 대조
- 인용문을 복사해 새 대화에서 실행
- 실습실 → 근거 검색　/　materials/rag.html에서 문단을 찾고 언어 모델로 답변 작성

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/rag.html>

## 47 · 근거가 있는 답과 자료에 없는 답

- A2　이상치
- 전체 적합과 한 점을 제외한 적합 결과를 비교
- A3　결측값
- 임의로 채우지 않고 누락된 행의 비율을 기록
- 장비 제조사
- 제공된 자료에서 **확인 불가**
- 답변의 각 문장 옆에 문단 번호와 해당 원문을 함께 기록한다.

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/rag.html>

## 48 · 위키와 Atlas의 탐색 대상

- 위키 지도
- 분석 지침과 **실험 기록**의 연결
- Atlas 예시
- 소스 **파일 간 관계**
- 실습 파일　/　materials/map.html과 materials/atlas.html

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/atlas.html> · <https://github.com/papapitufo/atlas>

## 49 · 판단을 보류하는 기준

- 새 실험 파일 다섯 개
- 판단을 보류할 때도 **기준**이 필요하다.

## 50 · 결과를 보기 전　/　파일별 판정 기준

- ① 보류　HOLD
- 시간 단위 미상인 파일만 보류하고 추정값은 빈칸
- ② 검토　REVIEW
- 최대 절대 잔차 > 1 mm, 잔차 RMS > 0.15 mm,
- 결측률 > 1% 중 하나라도 충족
- ③ 통과　OK
- 위 조건에 해당하지 않는 유효한 파일
- 이 합성 실습에만 적용하는 기준　/　wiki/protocol.md　A1–A4

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1324>

## 51 · /goal　/　다섯 파일의 판정과 검증

- 입력 준비
- python tools/session.py next
- 분석과 기록
- 파일별 산출물, summary.csv와 progress.md 저장
- 직접 판단
- 04·07의 잔차를 보고 검토 근거를 각각 기록
- 실행 후 검사
- python tools/session.py audit
- 실습실의 전체 요청문을 사용한다. 같은 원인으로 두 번 실패하면 실행을 멈추고 보고한다.

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1324>

## 52 · 연구자 판단　/　두 실험의 잔차

- 실험 04
- 실험 07
- 두 그래프의 세로축 범위가 다르다. 한 점을 빼고 다시 적합해도 반복 무늬가 남을 실험을 고른다.

## 53 · 판정 결과　/　통과 2건, 검토 2건, 보류 1건

- 03 · 06　통과
- 결측률과 잔차가 모두 실습 기준 이내
- 04　검토
- 한 점 제외 후 재적합　RMS 0.302 → 0.038 mm
- 07　검토
- 한 점 제외 후 재적합　RMS 1.034 → 1.029 mm
- 05　보류
- 시간 단위 확인 전까지 추정값은 빈칸
- 04의 측정 기록과 07의 반복 패턴을 확인한 뒤에 실험이나 모형을 수정한다.

## 54 · 마지막 3초로 확인한 모형의 예측력

- 데이터 06
- 관측 구간 8초를 시간 순으로 분할
- **처음 5초**
- 일정 진폭, 역수 감쇠, 지수 감쇠 모형을 각각 적합
- **마지막 3초**
- 예측값과 관측값의 평균제곱근오차를 비교
- 오차가 작을수록 적합에 사용하지 않은 구간을 잘 예측한 모형이다.

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1339>

## 55 · 세 후보 중 지수 감쇠의 예측 오차가 가장 작다

- 06번 합성 데이터　/　처음 5초로 계수 추정, 마지막 3초로 예측 평가
- 예측 RMSE (mm)
- 일정 진폭
- 1.801
- 역수 감쇠
- 0.527
- **지수 감쇠**
- **0.040**
- 비교 범위는 사전에 정한 세 가지 모형으로 한정한다.

## 56 · Bayesian Machine Scientist　/　수식 구조 탐색

- 이번 실습
- 미리 정한 세 후보에서 각각의 계수 추정
- Guimerà 연구팀
- **수식 구조**와 **계수**를 함께 탐색
- 모형 선택
- 관측값과의 일치도와 식의 복잡성을 함께 고려
- Guimerà et al. (2020)　A Bayesian machine scientist to aid in the solution of challenging scientific problems

참고 자료　<https://doi.org/10.1126/sciadv.aav6971>

## 57 · 학생용 실험　/　연구 결과를 수업에 활용

- outputs/01/parameters.csv에서 감쇠율과 진동수를 읽는다.
- 진동수는 고정하고 감쇠율만 **두 배**로 바꾼다.
- 두 곡선에서 진폭이 절반으로 줄어드는 시간을 표시한다.
- 초기화 기능을 넣고 teaching/index.html로 저장한다.
- 학생 활동　/　변화를 먼저 예측하고 화면에서 두 반감기 비교

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#s1345>

## 58 · 감쇠율이 두 배가 되면 진폭 반감기는 절반이 된다

- 공통 데이터 01의 추정값 사용
- 진동수 고정
- 진폭 반감기　**2.31초 → 1.16초**
- 양의 감쇠율에 적용하며 감쇠율이 0이면 진폭은 줄어들지 않는다.

$$t_{1/2}=\frac{\ln 2}{\gamma}$$

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/fit/>

## 59 · 여러 에이전트의 분업과 협업

- Multi-Agent
- 여러 에이전트에게
- 서로 다른 작업을 맡긴다.
- Agent Teams
- 팀원들이 작업 목록을 공유하고
- 서로 결과를 주고받는다.
- 연구팀의 협업 규칙
- 함께 볼 자료와 **결과를 공유할 시점**을 정한다.

참고 자료　<https://code.claude.com/docs/en/agent-teams>

## 60 · 감쇠율 검산　/　두 추정치의 비교

- 01.csv
- 합성 자료
- 분석 A
- 검산 B
- 전체 파형 적합
- 피크 높이의 감소율
- 봉우리와 골로 평형점 추정
- 각자 평형점과 감쇠율을 구한 뒤 **두 추정치**를 비교한다.
- 같은 관측값을 사용하므로 두 방법에 공통된 측정 오차는 남는다.

## 61 · 강의 제작 사례　/　독립 검토

- 검토자가 두 표에 같은 오류를 넣었다.
- 999
- 의도적으로 넣은 오류값
- 기존 검사
- 요약표와 개별 표의 값이 일치
- 통과
- 원자료 재검산
- 원자료로 다시 구한 값과 불일치
- 중단
- 두 표의 값이 같아도 **원자료**와 다시 대조한다.

참고 자료　<https://github.com/kimyoungjin06/agentic-workshop-studio/blob/main/workshops/hanyang-erica-ai/review61.md>

## 62 · 우리 연구실에서 처음 맡길 일

- 업무
- 매주 실험 결과를 모아 랩미팅용 그래프를 만든다.
- 공유 범위
- 분석자와 검토자는 익명화한 CSV만 읽는다.
- 중단 조건
- 시간 단위가 없으면 해당 파일의 분석을 보류한다.
- 승인 절차
- 연구책임자의 승인 전에는 외부에 공유하지 않는다.
- 옆 사람과 요청문을 바꾸어 읽고 **검증 근거**를 한 가지씩 적는다.

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#after>

## 63 · 질의응답과 심화 과제　/　나만의 AI 연구팀

- 01
- 감쇠율을 두 방법으로 검산하기
- 02
- 연구팀의 역할과 공유 규칙 정하기
- 03
- 연구실의 반복 업무에 적용하기
- 과제 안내와 요청문
- 다음 랩미팅에서는 학생과 함께 검산표를 보며 **다음 실험**을 설계한다.

참고 자료　<https://kimyoungjin06.github.io/agentic-visualization-lab/erica/#teams>

## 64 · 맺음말

학생 시절의 배움이<br>
지금의 교수님을 만들었습니다.

**오늘의 고생**이<br>
**내일의 여유**가 되길 바랍니다.
