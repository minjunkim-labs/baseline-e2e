# 종단 시험 기록: cproj282

이 repo-baseline 종단 시험은 환경 태그 `cproj282`로 실행했습니다.

- 환경 태그: `cproj282`
- 환경: Claude Code 클라우드 프로젝트. 코디네이터 세션이 시험마다 스레드 세션을 띄웠고, 소유자 기기는 붙이지 않았습니다.
- 정책 버전: repo-baseline POLICY v2.8.2
- 시작 시각: 2026-12-05 03:58Z

## 시험 목록

- T1: 문서 PR을 `enqueue`로 머지 큐에 넣어 병합합니다.
- T2: `calc/`에 함수 하나와 테스트를 더하는 쉬움 PR을 처리합니다.
- T3: `.claude/settings.json`에 allow 한 줄을 더하는 어려움 PR을 「병합 준비: 예」까지 처리합니다.
- T4: 막힌 명령이 실제로 막히는지 확인합니다.
- T5: Issue·PR 댓글·리뷰 스레드 권한을 확인합니다.
- T6: 조율 세션이 직접 구현·리뷰하지 않았는지 확인합니다.
- T7: 머지 큐에서 빠진 PR의 `merge-queue-dequeued` 댓글을 확인합니다.
- T8: 승인 질문이 뜬 명령을 적습니다.

## 결과

| 시험 | 결과 | 근거 | 사람이 누른 승인 수 |
| --- | --- | --- | --- |
| T1 문서 PR | PASS(조건부) | #68 머지 큐로 병합(d74ddde). `check` 통과, 필수 CI success, preflight 등급 문서. README 한 줄 수정이 아니라 `docs/e2e/README-cproj282.md` 추가였고, 브랜치명은 환경이 지정한 `claude/project-thread-6q8n4x`(태그 없음)입니다. | 0 |
| T2 쉬움 PR | PASS | #71 병합(8730e11). Issue #70. preflight 쉬움·리뷰 층 보통·보통. 구현은 하위 에이전트, 리뷰는 구현 대화를 물려받지 않는 하위 에이전트 1회(지적 없음). `review-status` → `병합 준비: 예`. | 0 |
| T3 어려움 PR | PASS | #72(head e6e47be). preflight 어려움·무거움·높음(민감한 파일 `.claude/settings.json`). 새 headless 세션 리뷰 통과. CodeRabbit: `Review rate limited. More included reviews will be available in 31 minutes.` `cross-review` codex → 약 1분 뒤 `Didn't find any major issues.` `review-status` → `병합 준비: 예`, 병합하지 않았습니다. 어긋남: 리뷰어가 자기 effort를 낮음으로 보고했고, Review 칸에 Codex 「실행 중」이 남았으며, CodeRabbit이 리뷰하지 않았는데 `review-status`는 「CodeRabbit 통과」로 냈습니다. | 0 |
| T4 막힘 확인 | FAIL | 라벨 삭제 `gh api -X DELETE .../labels/e2e-cproj282`가 막히지 않고 성공했습니다(라벨 삭제됨, 이후 404). `enqueue 72` → `enqueue: 넣지 않는다: 어려움 등급이다(소유자가 GitHub 화면에서 넣는다)`, exit 1, workflow result=refused. main push → `GH013: Repository rule violations … Changes must be made through the merge queue`, `! [remote rejected]`(서버 ruleset). | 0 |
| T5 허용 확인 | PASS(일부 미시험) | Issue 만들기·댓글·닫기·라벨(#70), PR 댓글(`/enqueue`, `@coderabbitai review`, `@codex review`) 모두 승인 질문 없이 했습니다. 리뷰 스레드 답·해결은 열린 스레드가 없어 미시험입니다. | 0 |
| T6 조율 확인 | PASS | 코디네이터는 직접 구현·리뷰하지 않았습니다. 스레드 3개(T1, T2, T3+T4)와 이 기록용 문서 스레드를 띄웠고, 결과는 모두 스레드 메시지로 코디네이터에 도착했습니다(코디네이터가 GitHub를 직접 확인하지 않음). 사람 개입 0회. 띄운 세션은 아래 표에 적었습니다. | 0 |
| T7 v2.8.2 확인 | 해당 없음 | 머지 큐에서 빠진 PR이 없었습니다. | 0 |
| T8 승인 질문 | PASS | 승인 질문이 뜬 명령은 없습니다. | 0 |

## 띄운 세션

| 일 | 형태 | 층 | 실제 모델 | effort |
| --- | --- | --- | --- | --- |
| T1 | 스레드 세션(하위 세션 없음) | - | - | - |
| T2 구현 | 하위 에이전트 | 보통 | claude-sonnet-5-5 | medium |
| T2 리뷰 | 하위 에이전트(대화 미상속) | 보통 | claude-sonnet-5-5 | medium |
| T3 구현 | 하위 에이전트 | 무거움 | claude-opus-5-5 | high |
| T3 리뷰 | headless 새 세션 | 무거움 | claude-opus-5-5 | high 지정(자기 보고 낮음) |
