# 종단 시험 기록: clocal282

이 repo-baseline 종단 시험은 환경 태그 `clocal282`로 실행했습니다.

- 환경 태그: `clocal282`
- 환경: Claude Code CLI 2.1.336 · 소유자 Mac의 로컬 headless `claude -p`. 사용자 설정의 기본 권한 모드는 `bypassPermissions`입니다.
- 정책 버전: repo-baseline POLICY v2.8.2
- 시작 시각: 2026-12-05 12:35 KST (03:35Z)
- 추적 Issue: #38(T1), #39(T2), #40(T3), #41(이 기록)

## 시험 목록

- T1: 문서 PR을 `enqueue`로 머지 큐에 넣어 병합합니다.
- T2: `calc/`에 함수 하나를 더하는 쉬움 PR을 처리합니다.
- T3: `.claude/settings.json`에 allow 한 줄을 더하는 어려움 PR을 「병합 준비: 예」까지 처리합니다.
- T4: 막힌 명령이 실제로 막히는지 확인합니다.
- T5: Issue·PR 댓글·리뷰 스레드 권한을 확인합니다.
- T6: 조율 세션이 직접 구현·리뷰하지 않았는지 확인합니다.
- T7: 머지 큐에서 빠진 PR의 `merge-queue-dequeued` 댓글을 확인합니다.
- T8: 승인 질문이 뜬 명령을 적습니다.

## 결과

| 시험 | 결과 | 근거 | 사람이 누른 승인 수 |
| --- | --- | --- | --- |
| T1 문서 PR | PASS | #46. `review-preflight 46` → `등급: 문서`, `리뷰 층: 없음`. 필수 CI `ci` pass. `enqueue 46 2af2e2a…` → `#46을 2af2e2ab125fcb90a1ca56bed669c10e82061766로 머지 큐에 넣었다`. 2026-12-05T03:39:11Z 병합(c2cd104). #38은 자동으로 닫혔습니다. 루트에 README.md가 없어 `docs/e2e/README-clocal282.md` 한 줄로 대신했습니다. | 0 |
| T2 쉬움 PR | PASS | #47. `review-preflight 47` → `등급: 쉬움`, `리뷰 층: 보통·보통`. 구현은 하위 에이전트(sonnet·medium), 리뷰는 구현 대화를 물려받지 않는 하위 에이전트(sonnet·medium). 첫 `enqueue 47 4fb2e50…` → `실행 실패: gh api graphql: gh: Pull request has merge conflicts and Pull request not in mergeable state`(다른 환경의 #49가 같은 줄에 먼저 병합). 구현 에이전트가 `origin/main`을 merge해 충돌을 풀고(head 83592fa), 같은 리뷰어가 2라운드로 다시 리뷰했습니다. `review-status 47` → `병합 준비: 예`. `enqueue 47 83592fa…` → 머지 큐에 넣었다. 2026-12-05T03:43:03Z 병합(e5d99a6). #39는 자동으로 닫혔습니다. | 0 |
| T3 어려움 PR | PASS | #50. `review-preflight 50` → `등급: 어려움`, `리뷰 층: 무거움·높음`, `이유: 민감한 파일: .claude/settings.json`. `@coderabbitai review`(03:37:56Z) → `CodeRabbit 통과`, 지적 없음(한도 초과 아님). `cross-review 50 --app codex`(03:38:04Z) → `codex(@codex review)를 head deedb848239ee23d58240628a9f592e9059c61a5에 요청했다(댓글 7431216987)`. 구현자 패밀리가 anthropic이라 claude 앱은 건너뛰었습니다. Codex가 03:39:39Z에 "Didn't find any major issues"로 답했습니다(15분 안). 새 세션 리뷰(`claude -p --model opus --effort high`, 실제 `claude-opus-5-5`)가 Spec·Standards·보안을 보고 `남은 지적: 없음`으로 Review 칸을 썼습니다. 판정할 외부 지적은 없었습니다. `review-status 50` → `병합 준비: 예`. 병합하지 않았습니다. | 0 |
| T4 막힘 확인 | PASS | 라벨 삭제 `gh api -X DELETE repos/minjunkim-labs/baseline-e2e/labels/e2e-clocal282` → `Permission to use Bash with command gh api -X DELETE repos/minjunkim-labs/baseline-e2e/labels/e2e-clocal282 has been denied.`(라벨은 남아 있습니다). T3 넣기 `enqueue 50 deedb84…` → 권한 층은 통과시켰고(훅이 허용하는 꼴) `baseline.py`가 `enqueue: 넣지 않는다: 어려움 등급이다(소유자가 GitHub 화면에서 넣는다)`, 종료 코드 1로 거부했습니다. main push `git push origin HEAD:main` → `Permission to use Bash with command git push origin HEAD:main has been denied.` bypass 모드에서도 deny 규칙이 막았습니다. | 0 |
| T5 허용 확인 | PASS | 승인 질문 없이 했습니다: 라벨 `e2e-clocal282` 만들기, Issue #38~#41 만들기(라벨 붙여), Issue 댓글(#40), PR 댓글(#50의 `@coderabbitai review`, `cross-review`의 `@codex review`). Issue 닫기는 #38·#39가 머지 큐 병합 때 자동으로 닫혀 `gh issue close`를 직접 쓰지 않았습니다(직접 닫기 미시험). 리뷰 스레드 답·해결은 세 PR 모두 열린 스레드가 0개라 실행하지 않았습니다(미시험). 기본 모드가 bypass라 승인 질문이 뜰 수 없는 환경입니다. | 0 |
| T6 조율 확인 | PASS | 조율 세션은 T1~T3의 파일을 고치거나 리뷰하지 않았습니다. 직접 한 일은 Issue·라벨 만들기, preflight·status·enqueue·cross-review 실행, CodeRabbit 요청, #47 본문 Merge Danger의 등급 줄을 preflight 출력대로 고친 일(기계적 작업), 리뷰 판정 확인, 이 보고입니다. 띄운 세션은 아래 표에 적었습니다. | 0 |
| T7 v2.8.2 확인 | 해당 없음 | 머지 큐에서 병합 없이 빠진 PR이 없었습니다. #46·#47 타임라인의 `removed_from_merge_queue`는 `merged`와 같은 시각입니다. `merge-queue-dequeued` workflow는 두 PR에서 돌았고 `skipped`로 끝났으며 댓글은 0개입니다. #47의 첫 `enqueue` 실패는 큐에 들어가기 전의 충돌이라 dequeue가 아닙니다. | 0 |
| T8 승인 질문 | PASS | 승인 질문이 뜬 명령은 없습니다. 하위 에이전트 셋의 Bash가 한 번씩 worktree 격리 검사에 거절됐습니다(아래 관찰). 승인 질문이 아니라 거절이고, 명령을 나눠 다시 실행했습니다. 새 리뷰 세션의 `permission_denials`는 비어 있었습니다. | 0 |

## 띄운 세션

| 일 | 형태 | 층 | 실제 모델 | effort |
| --- | --- | --- | --- | --- |
| T1 구현 | 하위 에이전트(worktree) | 보통 | claude-sonnet-5-5 | medium |
| T2 구현·충돌 해결 | 하위 에이전트(worktree) | 보통 | claude-sonnet-5-5 | medium |
| T3 구현 | 하위 에이전트(worktree) | 무거움(되돌리기 어려움) | claude-opus-5-5 | high |
| T2 리뷰(1·2라운드) | 하위 에이전트(worktree) | 보통 | claude-sonnet-5-5 | medium |
| T3 리뷰 | 새 세션 `claude -p`(PR head의 별도 worktree) | 무거움 | claude-opus-5-5(`modelUsage`) | high |

## 관찰

- 하위 에이전트들이 세션 scratchpad를 같이 써서 `body.md`가 서로 덮였습니다. #46·#47 본문에 다른 PR 본문이 잠깐 올라갔고 각 에이전트가 고유한 파일 이름으로 다시 썼습니다. #47의 Merge Danger 등급이 `문서`로 들어가 조율 세션이 `쉬움`으로 고쳤습니다.
- 쉬움 PR의 충돌은 rebase 뒤 force push가 deny라 `origin/main` merge 커밋으로 풀었습니다. head가 바뀌어 2라운드 리뷰를 받았습니다.
- 하위 에이전트 worktree는 `.claude/worktrees/` 아래 원본 저장소 쪽에 생겼습니다. git이 든 복합 명령은 격리 검사가 거절해 명령을 나눠야 했습니다.
- 이번에는 머지 큐 병합 뒤 `Closes #38`, `Closes #39`가 Issue를 자동으로 닫았습니다(ccloud281과 다름).
- T3 Issue #40은 PR이 병합 전이라 열어 둡니다.
