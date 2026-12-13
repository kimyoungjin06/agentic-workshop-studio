# 공개 기본값과 선택적 개인 설정

저장소를 열면 루트 AGENTS.md에서 작업을 시작한다. Claude와 Gemini는 같은 지침을 가져온다. 기본 기능은 Python 3.9 이상 표준 라이브러리로 확인한다. 개별 분석과 브라우저 실습은 해당 README의 환경을 따른다.

## 시작

```sh
python3 scripts/check_setup.py
python3 scripts/harness.py status
python3 scripts/harness.py new first-study
```

새 작업의 개요, 간단한 YAML 명세와 인계 양식은 runs/first-study/에 생긴다. 기존 이름은 덮어쓰지 않는다. 원본을 먼저 확인하고 합격 기준을 기록한 뒤 실행한다. 검증된 지식은 wiki/에, 선별한 과거 공개 자료는 archive/에 둔다.

## 개인화

원할 때만 `python3 scripts/harness.py init`을 실행하고 .local/profile.md를 편집한다. 에이전트는 AGENTS.md의 지시에 따라 이 파일을 읽는다. status는 파일 유무만 표시한다. 세션이 바뀌어도 같은 복사본에서 유지된다. 파일을 저장소 밖으로 옮기면 기본값으로 돌아간다.

개인 스킬은 .agents/skills/local-이름/SKILL.md에 둔다. 공식 [Ouroboros](https://github.com/Q00/ouroboros)의 인터뷰와 Seed는 선택 사항이다. 로컬 ouroboros-* 스킬은 공개 배포본에 포함하지 않는다. 외부 MCP 서버나 API 키 없이 아래 기본 절차를 사용할 수 있다.

Git 제외는 암호화가 아니다. .local/, runs/, private/, 개인 스킬은 직접 압축하거나 강제 추가하지 않는다. 비밀키나 개인 식별 자료를 프로필에 쓰지 않는다. 공유 전 git status와 내보내기 목록을 대조한다.

## 제공 스킬

- [research-brief](.agents/skills/research-brief/SKILL.md) — 새 작업의 목적과 제약을 정리하고 실제로 필요한 질문만 고른다.
- [quality-review](.agents/skills/quality-review/SKILL.md) — 완료 보고 전에 결과와 근거를 대조한다.
- [session-handoff](.agents/skills/session-handoff/SKILL.md) — 세션이 바뀌어도 작업을 재현할 인계 기록을 만든다.
- [knowledge-management](.agents/skills/knowledge-management/SKILL.md) — 실행 기록에서 검증한 지식만 위키로 옮긴다.
- [lecture-planning](.agents/skills/lecture-planning/SKILL.md) — 강의 대상과 시간을 기준으로 시연과 실습을 배치한다.
- [workshop-release](.agents/skills/workshop-release/SKILL.md) — 참가자용 자료와 강사 전용 자료를 구분해 검증한다.
- [lecture-emphasis](.agents/skills/lecture-emphasis/SKILL.md) — 대표 시안과 전체본, 저장 후 결과를 검토한다. [요청문](.agents/skills/lecture-emphasis/prompt.md)과 [검토표](.agents/skills/lecture-emphasis/review.md)를 함께 쓴다.
- [lecture-review](.agents/skills/lecture-review/SKILL.md) — [독립 검토자](.agents/skills/lecture-review/independent.md)를 역할별로 배정해 최초 요구사항을 대조하고 핵심 주장의 반론, 시안 오독, 실습 반례를 검증한다.

[강의 모듈](templates/lecture-module.md)과 [ERICA 전용 스킬](.agents/skills/erica-slides/SKILL.md)을 구분한다. 강의 참가자가 lab/만 열면 그 폴더의 별도 지침을 따른다.

## 검증

`python3 tests/test_harness.py`는 임시 복사본에서 기본 설정, 개인 설정, 중복 작업명, 경로 이탈, 개인정보 복사 여부를 검사한다. Git이 있으면 제외 규칙도 검사한다. 공통 스킬을 바꾸면 다른 두 저장소의 동명 스킬과 차이를 검토한다.
