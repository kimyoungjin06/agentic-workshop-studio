# ERICA 슬라이드 벤치마크

[강의 설계 개정안](guide.md) · [재사용 스킬](../../.agents/skills/erica-slides/SKILL.md) · [시안 HTML 소스](benchmark.html)

## 선택 근거

| 원본 | 가져올 원리 | ERICA에서의 사용 |
|---|---|---|
| [Open Design · Swiss International](https://github.com/nexu-io/open-design/blob/main/skills/deck-swiss-international/SKILL.md) | 16열 정렬, 단색 강조, 가는 구분선, S03 질문·S11 흐름·S08 비교·S07 가로 막대 | 전체 디자인의 기본. STPI의 여백과 강조 구절을 살린다. |
| [Course Module](https://github.com/nexu-io/open-design/blob/main/design-templates/html-ppt-course-module/example.html) | 참여자가 해야 할 행동과 완료 기준을 함께 안내 | 인계, 위키 검색, 파일 일괄 처리. 3행 안에 목표·실행·확인을 담는다. |
| [Cartesian](https://github.com/nexu-io/open-design/blob/main/design-templates/html-ppt-zhangzara-cartesian/example.html) | 결론을 제목에 쓰고 근거와 적용 한계를 가까이 배치 | SciSci 방식으로 실험 결과를 설명한다. 베이지 배경은 제외한다. |
| [Cobalt Grid](https://github.com/nexu-io/open-design/blob/main/design-templates/html-ppt-zhangzara-cobalt-grid/example.html) | 선명한 대비와 강한 제목 | 격자 배경이 데이터 눈금과 혼동될 수 있어 본문에서는 제외한다. |

원본 코드를 복사하지 않고 구조를 응용했다. Swiss 원본의 고정 팔레트와 글꼴은 한국어 강의 조건에 맞춰 바꿨다. 새 시안은 흰색, #0A283D, #006ABA 조합이다. 이 파랑은 시안용으로 선택한 색이다.

## 시안 여섯 장과 실제 적용 위치

1. **도입** · 02쪽. 질문 하나를 중앙에 두고 핵심 어구만 Black으로 강조한다.
2. **기능의 확장** · 04~08쪽 요약. 영수증 하나를 유지하며 가능한 행동을 차례로 드러낸다.
3. **같은 숫자와 다른 설명** · 17쪽. 단위가 없는 표와 있는 표를 같은 위치에서 대조한다.
4. **새 세션 실습** · 33쪽. 명령을 읽는 동안 화면을 유지하고 체크 결과를 보여 준다.
5. **연구 결과** · 43쪽. 세 막대는 강사용 compare.py의 예측 RMSE에 비례한다. BMS 실행값으로 표기하지 않는다.
6. **마무리** · 47쪽. 파란 전면 배경은 선택안이다. 원본 하단을 유지하기 어려우면 첫 장과 같은 흰 배경을 쓴다.

비교용 화면의 상단 템플릿명과 하단 탐색기는 제작자용이다. Canva에서는 원본의 하단 그룹을 그대로 사용한다. 시안은 기본 Codex 대비 스킬 효과를 검증한 실험 결과가 아니다.

## 리허설

- 47장 진행표가 현행 실습서보다 우선한다. 현행 실습서의 12:10 A/B를 개정안에서는 12:30으로 옮긴다. 1부 후반과 2부의 명령은 유지한다.
- 강사 시연은 실제 성공 화면과 개념 예시를 구분한다. 현장 인터넷이 불안정하면 저장한 화면과 인계 복구본을 쓴다.
- HTML 파일은 내려받아 브라우저로 연다. 좌우 방향키로 이동한다. 저장소 버전은 웹 폰트를 불러온다. 참가자용 실습에는 포함하지 않는다.
