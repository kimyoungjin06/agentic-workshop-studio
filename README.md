# agentic-workshop-studio

**스킬로 연구 결과와 실습 예제를 강의로 구성합니다.** 청중, 발표 시간, 학습자가 할 일을 정한 뒤 목차와 대표 시안을 만들고 검토합니다.

## 제작 사례 · ERICA AI 연구 실습

[공개 Canva 발표자료](https://kimyoungjin06.my.canva.site/erica-ai)는 연구 업무를 고르고, 분석을 재실행하고, 결과를 검증하는 과정을 다룹니다. [참가자 실습실](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/)에서 사용한 실습 자료를 볼 수 있습니다.

[강의 진행 기준](workshops/hanyang-erica-ai/guide.md) · [강사 복구 절차](workshops/hanyang-erica-ai/instructor.md) · [이전 제작 기록](archive/README.md)

## 내 강의로 시작하기

Codex에서 저장소를 열고 `$faculty-slides`와 주제, 청중, 시간을 입력합니다.

```text
$faculty-slides 대학원생 대상 30분 강의를 설계해 줘.
CSV로 새 데이터를 예측한 사례를 사용하고, 학생이 예측 오차를 직접 비교하게 해 줘.
목차와 대표 시안을 먼저 보여 주고, 실습 시간과 복구 방법을 점검해 줘.
```

[발표 제작 스킬](.agents/skills/faculty-slides/SKILL.md) · [디자인 7단계](.agents/skills/lecture-emphasis/SKILL.md) · [강의 검토](.agents/skills/lecture-review/SKILL.md) · [재사용 강의 모듈](lecture-modules/README.md)

[CSV 연구 예제](https://github.com/kimyoungjin06/agentic-research-lab)와 [시각화·웹 보고서](https://github.com/kimyoungjin06/agentic-visualization-lab)를 입력으로 사용할 수 있습니다.

## 작업 환경

Codex는 [AGENTS.md](AGENTS.md)를 읽습니다. Claude Code와 Gemini CLI도 같은 지침을 가져옵니다. [스킬과 개인 설정](HARNESS.md) · [설계 기준](DESIGN.md) · [현재 상태](HANDOFF.md)

- **시작 전 확인** — 저장소 루트에서 `python3 scripts/check_setup.py`로 지침 연결과 필수 파일을 검사합니다. 이 검사는 Python 3.9 이상 표준 라이브러리만 사용합니다. 개별 예제의 실행 환경은 해당 안내서를 따릅니다.
- **개인 설정** — 선택 사항입니다. `python3 scripts/harness.py init`으로 Git에서 제외되는 로컬 설정을 만듭니다.
- **기록** — 초안과 로그는 로컬 `runs/`에, 검증된 지식은 [Wiki](wiki/index.md)에 남깁니다. 이전 공개 판은 Git 이력에서 확인합니다.

[MIT 라이선스](LICENSE) · 외부 자료는 각 출처의 이용 조건을 확인하세요.
