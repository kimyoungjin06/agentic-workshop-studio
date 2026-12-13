---
name: analyze-oscillation
description: 강사용 합성 진동 CSV에 lab의 단위와 잔차 지침을 적용하고 결과를 검산한다.
---

lab에서 wiki/protocol.md를 읽고 시간 단위가 없는 입력은 추정값 없이 보류한다. 원본과 1부 결과를 보존한다.
scripts/analyze.py의 load와 fit을 재사용하는 python scripts/batch.py를 실행한다. outputs/summary.csv, 파일별 parameters.csv와 figure.png, figure.pdf, report.md, runs/part2/progress.md를 대조한다. python tools/session.py audit 후 잔차의 최대값과 반복 패턴을 확인한다.
