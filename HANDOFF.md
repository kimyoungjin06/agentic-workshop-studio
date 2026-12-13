# ERICA 강의 인계

[발표 61장](workshops/hanyang-erica-ai/slides61.md)과 [실습서](workshops/hanyang-erica-ai/README.md)는 12:00~14:00 기준이다. 첫 20분은 이론, 12:30에 두 요청을 비교한다. 같은 lab에서 save와 새 대화 check로 1부와 2부를 잇는다. 원본 37쪽과 이전 26장 원고는 보관한다.

- [검토 기록](workshops/hanyang-erica-ai/review61.md)에 시안, 본문, 저장 후 확인 항목을 구분했다. 47장 진행표는 이전 판이다. 현장 시간은 별도 실측한다.
- [강사 리허설](workshops/hanyang-erica-ai/instructor.md)의 second, save, check, next, audit, 06 예측 오차 검사를 다시 통과했다.
- 모의 정산과 반감기 비교 파일은 materials에 있다. 별도 세션에서 만든 세 화면을 C, A, B 순으로 비교한다. 조건당 1회다. 참가자 ZIP과 1부 복구 ZIP은 실습실에서 내려받는다.
- 발표 전 실험 웹페이지와 현장 권한, 글꼴을 확인한다.

## 공개 기본값과 개인화

[사용 안내](HARNESS.md)에서 시작한다. 공통 스킬 네 개와 분야별 절차를 연결했다. 설정 유무와 중복 생성 방지를 별도 복사본에서 검사했다. 다음 프로젝트는 scripts/harness.py new로 작업 기록을 만들고 원본 예제를 보존한다.

[비판 검토](.agents/skills/lecture-review/SKILL.md)를 구성·시안·전체 검토에 연결했다. 52쪽에서 잘못된 판정 사유가 자동 검사를 통과하는 반례를 다룬다. [검토 기록](workshops/hanyang-erica-ai/review61.md)과 강사 안내를 함께 확인한다.

[독립 검토 1차](workshops/hanyang-erica-ai/review61.md)를 마쳤다. 이후에는 단계별 새 검토자를 사용한다. 인계문 및 산출물 검증 누락은 강사 안내로 보완했으며 코드 수정과 재검증은 남았다.

## 독립 재검토 후 수정본

앞선 미해결 목록 중 인계 검증과 산출물 검사는 수정했다. [검토 결과](workshops/hanyang-erica-ai/review61.md)와 [강사 준비](workshops/hanyang-erica-ai/instructor.md)를 따른다. 강사 코드에는 스킬 복사와 재실행 검증을 포함한다. 두 패키지는 python3 scripts/check_participant_packages.py 경로 명령으로 함께 확인한다. 원고 번호는 표지와 목차 포함 기준이다.
