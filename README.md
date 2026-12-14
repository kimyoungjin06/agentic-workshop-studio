# agentic-workshop-studio

**강의 주제와 학습 목표를 발표자료, 실습, 강사 대본으로 발전시키는 작업 공간입니다.** 새 강의를 기획하거나 기존 자료를 검토하고, 다음 강의에서 다시 쓸 활동과 행사별 기록을 나누어 보관합니다.

## 내 강의로 시작하기

Codex에서 이 저장소를 열고 새 대화에 `$faculty-slides`와 주제를 입력하세요. 기존 발표자료 없이도 시작할 수 있습니다. 청중, 시간, 수강생이 직접 할 일을 덧붙이면 실습 범위를 조정하기 쉽습니다.

```text
$faculty-slides 대학원생 대상 30분 강의를 만들어 줘. 주제는 설문 응답률이야.
A는 100명 중 80명, B는 300명 중 60명이 응답한 가상 사례를 써 줘.
학생이 전체 응답률을 먼저 예측하고, 단순 평균과 다른 이유를 설명하게 해 줘.
목차와 대표 시안부터 보여 줘. 정답은 예측을 받은 뒤 공개해 줘.
```

기본 스타일은 **학술 미니멀**입니다. 흰 바탕에 왼쪽 정렬, Pretendard 굵기와 파란 강조색을 사용합니다. 기존 디자인은 직접 지정한 경우에만 참고합니다.

### 기존 강의 검토하기

```text
$faculty-slides [Canva 링크]의 발표자료를 2시간 강의 기준으로 독립 검토해 줘.
발표자, 처음 온 교수, 설치가 늦어진 참가자로 리허설하고 원본은 유지해 줘.
```

[제작 스킬](.agents/skills/faculty-slides/SKILL.md)을 다른 프로젝트의 `.agents/skills/faculty-slides/SKILL.md`로 복사해도 됩니다. 새 대화에서 스킬이 보이지 않으면 파일 경로를 직접 지정하세요. Canva 편집에는 별도 연결과 디자인 권한이 필요합니다.

| 목적 | 시작할 곳 |
|---|---|
| 강의 구성과 대표 시안 만들기 | [디자인 7단계](.agents/skills/lecture-emphasis/SKILL.md) · [복사용 프롬프트](.agents/skills/lecture-emphasis/prompt.md) |
| 발표 시간과 실습 가능성 점검하기 | [독립 검토](.agents/skills/lecture-review/SKILL.md) |
| 활동을 다른 수업에서 재사용하기 | [강의 모듈](lecture-modules/README.md) · [뉴턴의 냉각 법칙 예제](lecture-modules/cooling/README.md) |

## 적용 사례 · 한양대학교 ERICA AI 이니셔티브 세미나

감쇠진동 분석을 새 세션에서 이어가는 120분 실습 강의입니다. 참가자는 시작 파일의 압축을 풀고 `lab` 폴더만 Codex에서 엽니다.

[참가자 실습실](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/) · [시작 파일](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/start.zip) · [1부 복구본](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/resume.zip)

- **참가자** · [실습서](workshops/hanyang-erica-ai/README.md)
- **강사** · [강의 가이드](workshops/hanyang-erica-ai/guide.md) · [54장 발표 원고](workshops/hanyang-erica-ai/slides54.md) · [발표 대본](workshops/hanyang-erica-ai/speaker.md) · [리허설 시간표](workshops/hanyang-erica-ai/rehearsal54.md) · [현장 운영](workshops/hanyang-erica-ai/field.md) · [복구 절차](workshops/hanyang-erica-ai/instructor.md)
- **제작 기록** · [ERICA 슬라이드 스킬](.agents/skills/erica-slides/SKILL.md) · [템플릿 개선 계획](workshops/hanyang-erica-ai/template-plan.md) · [템플릿 비교](workshops/hanyang-erica-ai/benchmark.md)
- **이전 판** · [64장](workshops/hanyang-erica-ai/slides64.md) · [26장](workshops/hanyang-erica-ai/slides.md)

## 함께 쓰는 저장소

[연구 분석](https://github.com/kimyoungjin06/agentic-research-lab) · [시각화·교보재](https://github.com/kimyoungjin06/agentic-visualization-lab) · [강의 제작](https://github.com/kimyoungjin06/agentic-workshop-studio)

각 저장소는 따로 사용할 수 있습니다. 위의 설문 예시는 한 주제를 연구 분석, 교보재 제작, 강의 설계로 이어 가는 방법을 보여 줍니다.

## 작업 환경

Codex는 [AGENTS.md](AGENTS.md)를 읽습니다. Claude Code와 Gemini CLI도 같은 지침을 가져옵니다. [스킬과 개인 설정](HARNESS.md) · [설계 기준](DESIGN.md) · [현재 상태](HANDOFF.md)

- **시작 전 확인** — 저장소 루트에서 `python3 scripts/check_setup.py`로 지침 연결과 필수 파일을 검사합니다. 이 검사는 Python 3.9 이상 표준 라이브러리만 사용합니다. 개별 예제의 실행 환경은 해당 안내서를 따릅니다.
- **개인 설정** — 선택 사항입니다. `python3 scripts/harness.py init`으로 Git에서 제외되는 로컬 설정을 만듭니다.
- **기록** — 초안과 로그는 로컬 `runs/`에, 검증된 지식은 [Wiki](wiki/index.md)에 남깁니다. 공개 가능한 이전 자료는 `archive/`에 선별해 보관합니다.

[MIT 라이선스](LICENSE) · 외부 자료는 각 출처의 이용 조건을 확인하세요.
