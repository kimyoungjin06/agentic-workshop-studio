# agentic-workshop-studio

**강의 기획·제작·보관** · [강의 모듈](lecture-modules/README.md)을 재사용하고, 행사별 원고와 실습 파일을 보존합니다. ERICA 세미나는 첫 적용 사례입니다.

## 발표자료 제작 스킬

기본 스타일은 **학술 미니멀**입니다. 주제만으로 시작할 수 있습니다. 참고 발표를 검색하지 않고 흰 바탕, 왼쪽 정렬, Pretendard 굵기와 파란 강조색으로 구성합니다. 기존 디자인은 직접 지정한 경우에만 사용합니다.

Codex에서 이 저장소를 프로젝트로 열고 새 대화에 아래처럼 입력합니다. [faculty-slides](.agents/skills/faculty-slides/SKILL.md)는 한 파일로도 사용할 수 있습니다. 다른 프로젝트에서는 해당 파일을 `.agents/skills/faculty-slides/SKILL.md`에 복사한 뒤 새 대화를 시작합니다. 자동 검색이 안 되면 파일 경로를 직접 지정합니다. Canva 편집에는 별도 연결과 대상 디자인 권한이 필요합니다.

```text
$faculty-slides 대학원생 대상 50분 세미나를 만들어 줘. 주제는 이상치 탐지야.
청중이 그래프에서 이상점을 구별하는 게 목표야. 목차와 대표 시안부터 보여 줘.
```

```text
$faculty-slides 이 Canva 링크의 발표자료를 2시간 강의 기준으로 독립 검토해 줘.
발표자, 처음 온 교수, 설치가 늦어진 참가자로 리허설하고 원본은 유지해 줘.
```

## 다음 강의 준비

[54장 리허설과 시간표](workshops/hanyang-erica-ai/rehearsal54.md) · [54장 발표 멘트](workshops/hanyang-erica-ai/speaker.md) · [강의 가이드](workshops/hanyang-erica-ai/guide.md) · [템플릿 개선 계획](workshops/hanyang-erica-ai/template-plan.md) · [템플릿 비교](workshops/hanyang-erica-ai/benchmark.md) · [슬라이드 스킬](.agents/skills/erica-slides/SKILL.md)

[새 54장 진행표와 발표 메모](workshops/hanyang-erica-ai/slides54.md) · 120분. [디자인 7단계](.agents/skills/lecture-emphasis/SKILL.md) · [복사용 프롬프트](.agents/skills/lecture-emphasis/prompt.md) · [현장 운영과 검토](workshops/hanyang-erica-ai/field.md)

[이전 64장](workshops/hanyang-erica-ai/slides64.md)과 [이전 26장](workshops/hanyang-erica-ai/slides.md)은 보관용입니다.

## 공개 기본값과 개인 설정

[기본 사용법과 스킬](HARNESS.md) · 설정 없이 바로 시작할 수 있습니다. 선택적으로 `python3 scripts/harness.py init`을 실행하면 Git에서 제외되는 개인 설정 파일이 생깁니다.

## 시작하기

[참가자 실습실](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/) · [시작 파일](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/start.zip) · [1부 복구본](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/resume.zip)

1. [공통 지침](AGENTS.md), [설계 기준](DESIGN.md)과 [현재 상태](HANDOFF.md)를 읽습니다.
2. [참가자 실습서](workshops/hanyang-erica-ai/README.md), [발표 54장](workshops/hanyang-erica-ai/slides54.md), [강사 리허설과 복구](workshops/hanyang-erica-ai/instructor.md)를 확인합니다. 참가자는 [실습실](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/)에서 시작 ZIP을 풀고 lab만 엽니다.
3. 저장소 루트에서 `python3 scripts/check_setup.py`로 지침 연결과 필수 파일을 검사합니다. Python 3 표준 라이브러리만 사용합니다.

Codex는 AGENTS.md를 읽습니다. Claude Code와 Gemini CLI는 각각 CLAUDE.md와 GEMINI.md에서 같은 파일을 가져옵니다. 규칙 변경은 AGENTS.md에서만 합니다.

## 자료 관리

[Wiki](wiki/index.md)에 검증된 지식을 모읍니다. runs/는 로컬 작업 공간이고 archive/는 공개 가능한 과거 기록을 선별해 두는 곳입니다.

[연구](https://github.com/kimyoungjin06/agentic-research-lab) → [시각화](https://github.com/kimyoungjin06/agentic-visualization-lab) → [강의 백업](https://github.com/kimyoungjin06/agentic-workshop-studio)

[MIT 라이선스](LICENSE) · 외부 자료는 각 출처의 이용 조건을 확인하세요.
