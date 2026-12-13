# 강사 리허설과 복구

[본문 26장](slides.md) · [시간표와 요청문](README.md) · [분석 기준](lab/wiki/protocol.md)

기존 템플릿은 발표 목록에서 제외한다. 본문 12~21쪽이 1부, 22~37쪽이 2부다. 참가자에게 lab, materials, README.md를 제공한다. reference는 강사 전용 예제다. 실제 장비 데이터와 계정 정보는 사용하지 않는다. 수업 전 Python 환경과 CSV 저장을 확인한다.

## 1부 복구

참가자 폴더를 보존하고 새 위치에 배포본 lab을 복사한다. reference/lab/scripts/analyze.py와 reference/lab/runs/part1/spec.md를 같은 상대 경로에 복사한다. 복사본 lab에서 아래를 실행한다.

```sh
python -m pip install -r requirements.txt
python tools/session.py second
python scripts/analyze.py data/01.csv
python scripts/analyze.py data/02.csv
python tools/session.py save
```

01과 02는 같은 관측이다. 감쇠율 0.299895 s⁻¹, 진동수 1.250035 Hz 부근인지 대조한다. 참가자가 받은 spring.csv는 다른 실험이므로 이 수치로 채점하지 않는다. 01의 계수로 교보재를 구성할 때 양의 감쇠율을 두 배로 만들면 반감기는 2.31초에서 1.16초로 바뀐다. 주기를 고정하는 모형이라는 가정을 짚는다.

## 2부 복구

같은 폴더에서 새 대화를 연다. reference/lab/scripts의 batch.py와 compare.py를 scripts/에 복사한다. 두 파일은 강사용 analyze.py의 함수 규격을 사용한다.

```sh
python tools/session.py check
python tools/session.py next
python scripts/batch.py
python tools/session.py audit
python scripts/compare.py
```

03과 06은 통과, 04와 07은 검토, 05는 추정값을 비운 채 보류한다. [검증한 예시 표](reference/summary.csv)와 대조한다. 06의 예측 RMSE는 일정 1.80107, 역수 0.52724, 지수 0.04002 mm다. audit는 파일과 일부 수치를 검사한다. 연구자가 원인과 해석을 검토한다.

## 시연 범위와 출처

- [Ouroboros](https://github.com/Q00/ouroboros), [Hermes Agent](https://github.com/NousResearch/hermes-agent), [OpenClaw](https://github.com/openclaw/openclaw)는 비교 토론만 한다.
- map.html은 실습 위키 3개 문서의 정적 지도다. rag.html은 문자 조각의 일치도를 활용한 검색 실습이다. 답변 생성은 인용문을 복사해 에이전트에 요청한다. 문서 안에 없는 제조사는 미확인으로 두고, 검증된 내용만 wiki에 반영한다.
- [Atlas](https://github.com/papapitufo/atlas)의 예시 지도에는 별도 [MIT 고지](materials/Atlas-LICENSE.txt)가 적용된다. 선별된 예시 구조이며 참가자 폴더를 실시간 분석하지 않는다.
- [연구 모델](https://github.com/kimyoungjin06/agentic-research-lab/tree/0fb1ec8f7e20407f1c00a00e46ce5175b5ebe67ee0f7ca1806b37696905f71cb) · [웹 교보재](https://github.com/kimyoungjin06/agentic-visualization-lab/tree/48112080909e4ba5a525218270b2fdd11cf1aa16b4cf2c6c1ae1db4777586b2b). 웹 화면과 강사용 코드의 결과물은 별도로 관리한다.
