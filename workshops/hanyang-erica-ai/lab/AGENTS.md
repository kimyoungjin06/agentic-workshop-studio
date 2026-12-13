# 감쇠진동 연구실 운영 지침

- 현재 요청한 단계만 수행한다. data와 tools는 읽기 전용으로 취급한다. 입력 추가는 tools/session.py의 단계별 명령을 사용한다.
- 명세와 실행 기록은 runs, 산출물은 outputs에 둔다. 승인된 공통 지식은 wiki에서 관리한다. 이 실습에는 합성 데이터를 쓴다.
- HANDOFF.md가 있으면 새 세션 시작 시 먼저 읽고 python tools/session.py check를 실행한다. 변경이 있으면 해당 경로와 원인을 우선 보고한다.
- 2부에서는 scripts/analyze.py와 1부 산출물을 보존하고 새 처리는 scripts/batch.py에서 구현한다. 구체적인 파일 처리 기준은 wiki/protocol.md에서 찾는다.
- 실제 실행한 검증과 연구자가 판단할 항목을 구분해 기록한다.
