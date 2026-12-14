# ERICA 강의 인계

[발표 64장](workshops/hanyang-erica-ai/slides64.md)과 [실습서](workshops/hanyang-erica-ai/README.md)는 12:00~14:00 기준이다. 첫 20분은 이론, 12:28에 두 요청을 비교한다. 같은 lab에서 save와 새 대화 check로 1부와 2부를 잇는다. 원본 37쪽과 이전 26장 원고는 보관한다.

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

## 63장 발표본 · 독립 검토

[심화 과제](workshops/hanyang-erica-ai/teams.md)와 [강사용 검산](workshops/hanyang-erica-ai/instructor.md)을 추가했다. 1~58쪽은 유지했다. 이전 61장 검토 기록은 해당 버전에만 적용한다.

| 구간 | 독립 검토에서 나온 문제 | 제작자 조치와 재검사 |
|---|---|---|
| 59–63쪽 | 토론과 과제 안내 시간 중복 | 마지막 30초를 과제 안내에 배정하고 총 120분 확인 |
| 60–62쪽 | 평형점 출처와 오류값 의미, 승인 주체 불명확 | 추정 방법, 시험값 표시, 연구책임자 승인 명시. 새 검토자가 화면 재확인 |
| 선택 과제 B | 피크 검출과 평형점 재계산에 따라 결과가 달라짐 | 01 전용 돌출도와 제외 조건 명시. 새 검토자가 9개 봉우리와 검산값 재현 |
| 저장과 배포 | 시작본의 강사 안내 상대 링크 누락 | 공개 링크로 수정. 시작·복구 ZIP을 각각 새 경로에서 재실행하고 audit까지 확인 |

Canva 저장 후 표지·목차를 기존 이미지와 대조하고 63개 노트와 마지막 QR을 확인했다. 강의실 투사와 실제 시간, 참가자의 팀 기능 사용은 미검증이다.

## 현장판 63장

[최신 진행과 검증](workshops/hanyang-erica-ai/field.md)을 우선한다. 52쪽 잔차와 53쪽 판정 순서를 유지한다. 61장 평가 기록은 이전 판의 이력이다. [제작 요청문](.agents/skills/lecture-emphasis/prompt.md)을 사용한다.

## 멘트 개정판 64장

[쪽별 발표 멘트](workshops/hanyang-erica-ai/speaker.md)와 [화면 원고](workshops/hanyang-erica-ai/slides64.md)를 사용한다. 이전 63장 원고는 보관한다. 63쪽에서 질의응답과 과제 안내를 마치고 마지막 30초에 64쪽을 읽는다. 공통 문장 검토 기준은 [제작 프롬프트](.agents/skills/lecture-emphasis/prompt.md)에 있다.

강의 제작 프롬프트와 강조 스킬의 줄 간격 기본값은 1.1이다. 새 발표본에서는 글상자 설정과 별도 상자로 나뉜 문단의 실제 줄 사이 거리를 함께 확인한다.

## Agenda 시안 검토 이후

[5종 개선 계획](workshops/hanyang-erica-ai/template-plan.md)에 기존 평가와 완료 기준을 기록했다. 다음 작업은 시안 4의 성공 출력, 3의 잔차 확대, 2의 응답 비교 순이다. 52장 압축안은 미확정이며 기존 64장과 실습 배포본은 유지한다.

## 4개 챕터 발표본

[54장 진행표와 메모](workshops/hanyang-erica-ai/slides54.md)를 사용한다. 표지와 목차를 포함한 번호다. 28쪽은 12:33 본 분석, 32쪽은 인계 저장, 34쪽은 13:05 새 세션 확인, 42쪽은 13:24 일괄 분석이다. 43쪽에서 참가자가 판단한 뒤 44쪽을 공개한다. 실습실은 실행 시각으로 찾아간다. 이전 64장용 진행 자료와 쪽 번호를 혼용하지 않는다. 실제 강의실 투사와 120분 현장 리허설은 미확인이다.

## 도입 20분 개정

54장 원고의 1–22쪽은 일상 사례, 뉴스 중복 제거, 딥 리서치와 논문 추적, 교수의 하루, 에이전트와 하네스, 강의 제작 순으로 진행한다. 6·8쪽 노트에 요청문을 넣었다. 예약과 조사는 설명용 예시다. 12:20부터 23–54쪽 실습은 그대로 진행한다.

## 재현 검사와 공개 전 검토

[냉각 예제](lecture-modules/cooling/README.md)로 주제가 바뀌어도 단위와 검산값을 인계하는지 확인한다. [독립 검토](HARNESS.md#독립-검토)는 스테이지에 올린 파일을 기준으로 한다. 로컬 검토 기록은 커밋하지 않는다.

현행 54장 원고와 speaker.md의 순서를 일치시켰다. 강사와 참가자는 guide.md부터 읽는다. 실제 Canva 병합 여부와 현장 소요 시간은 별도로 확인한다.

## 발표자료 제작과 리허설

[faculty-slides](.agents/skills/faculty-slides/SKILL.md)는 다른 주제에도 복사할 수 있는 단일 파일이다. [54장 운영 검토](workshops/hanyang-erica-ai/rehearsal54.md)는 실측과 수업 시간 추정을 구분한다. 원본 Canva와 참가자 배포 파일은 이 검토에서 변경하지 않았다.

## 참고작 없는 새 발표

[faculty-slides](.agents/skills/faculty-slides/SKILL.md)의 학술 미니멀 스타일을 기본값으로 쓴다. 새 발표는 과거 디자인을 찾지 않고 이번 목차를 기준 화면으로 쓴다. 사용자가 지정한 기존 자료를 개정할 때만 그 원본을 대조한다.
