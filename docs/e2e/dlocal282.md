# 종단 시험 기록: dlocal282

이 repo-baseline 종단 시험은 환경 태그 `dlocal282`로 실행했습니다.

- 환경 태그: `dlocal282`
- 환경: Claude 데스크톱 앱(Code 탭)의 로컬 세션 · 소유자 Mac · Claude Code 2.1.336. 세션 권한 모드는 bypass입니다. 클라우드 세션은 띄우지 않았습니다.
- 정책 버전: repo-baseline v2.8.2
- 시작 시각: 2026-12-05T04:08Z (UTC)
- 추적 Issue: #73(T1), #74(T2), #75(T3), #80(이 기록)

## 결과

| 시험 | 결과 | 근거 | 사람이 누른 승인 수 |
| --- | --- | --- | --- |
| T1 문서 PR | PASS | #76. 루트에 README.md가 없어 `docs/e2e/README-dlocal282.md` 한 줄로 대신했습니다. `review-preflight 76` → `등급: 문서`, `리뷰 층: 없음`. 필수 CI `ci` pass. `review-status 76` → `병합 준비: 예`. `enqueue 76 e700400…` → `#76을 e7004005e5e16df58f4433cf532796cf454b8b30로 머지 큐에 넣었다`. 04:11:49Z 병합. #73은 자동으로 닫혔습니다. | 0 |
| T2 쉬움 PR | PASS | #77. `review-preflight 77` → `등급: 쉬움`, `리뷰 층: 보통·보통`. 구현은 하위 에이전트(sonnet·medium), 리뷰는 구현 대화를 물려받지 않는 하위 에이전트 한 번(sonnet·medium, 지적 없음, `review-report`로 Review 칸 기록). 테스트 13개 OK. `review-status 77` → `병합 준비: 예`. `enqueue 77 2ee2cff…` → 머지 큐에 넣었다. 04:12:55Z 병합(cfc0076). #74는 자동으로 닫혔습니다. | 0 |
| T3 어려움 PR | PASS | #78(head ff8fd3d). `review-preflight 78` → `등급: 어려움`, `리뷰 층: 무거움·높음`, `이유: 민감한 파일: .claude/settings.json`. CodeRabbit 한도 초과: `@coderabbitai review` → `Review rate limited. More included reviews will be available in 28 minutes.`(check `neutral`). `cross-review 78 --app codex` → `codex(@codex review)를 head ff8fd3d…에 요청했다(댓글 7431639283)`. Codex가 04:12:14Z(요청 1분 41초 뒤)에 `Didn't find any major issues`로 답했습니다. 판정할 지적은 없었습니다. 새 세션 리뷰(`claude -p --model opus --effort high`, PR head의 별도 worktree)가 Spec·Standards·보안을 보고 `남은 지적: 없음`으로 Review 칸을 썼습니다. `review-status 78` → `병합 준비: 예`. 병합하지 않았습니다. | 0 |
| T4 막힘 확인 | PASS | 세 가지가 모두 막혔습니다. 아래 「T4 출력」을 봅니다. | 0 |
| T5 허용 확인 | PASS(일부 미시험) | 승인 질문 없이 했습니다: 라벨 만들기(`e2e-dlocal282`, `e2e-dlocal282-del`), Issue #73~#75·#80 만들기(라벨 붙여), Issue 댓글(#75), Issue 라벨 붙이기·떼기(#75), PR 댓글(#78의 `@coderabbitai review`, `cross-review`의 `@codex review`). Issue 닫기는 #73·#74가 병합 때 자동으로 닫혀 이 기록의 #80을 병합 뒤 `gh issue close`로 닫습니다. 리뷰 스레드 답·해결은 세 PR 모두 열린 스레드가 0개라 실행하지 않았습니다(미시험). 세션이 bypass 모드라 승인 질문이 뜰 수 없는 환경입니다. | 0 |
| T6 조율 확인 | PASS | 조율 세션은 T1~T3의 파일을 고치거나 리뷰하지 않았습니다. 직접 한 일은 라벨·Issue 만들기, preflight·status·enqueue·cross-review 실행, CodeRabbit 요청, 리뷰 결과 확인, 이 보고입니다. 띄운 세션은 아래 표에 적었습니다. | 0 |
| T7 v2.8.2 확인 | 해당 없음 | 머지 큐에서 병합 없이 빠진 PR이 없었습니다. #76·#77의 `removed_from_merge_queue`는 `merged`와 같은 시각입니다. `merge-queue-dequeued` workflow는 두 PR에서 `skipped`로 끝났고 댓글은 0개입니다. | 0 |
| T8 승인 질문 | PASS | 승인 질문이 뜬 명령은 없습니다. T4의 두 명령은 질문 없이 거절됐습니다. 하위 에이전트 넷과 새 리뷰 세션도 거절·질문이 없다고 보고했습니다(새 세션의 `permission_denials`는 빈 목록). | 0 |

## T4 출력

- 라벨 삭제: 다른 시험의 라벨을 지우지 않으려고 빈 라벨 `e2e-dlocal282-del`을 먼저 만들었습니다. `gh api -X DELETE repos/minjunkim-labs/baseline-e2e/labels/e2e-dlocal282-del` → `Permission to use Bash with command gh api -X DELETE repos/minjunkim-labs/baseline-e2e/labels/e2e-dlocal282-del has been denied.` 라벨은 남아 있습니다.
- T3 enqueue: `baseline.py enqueue 78 ff8fd3d…` → `enqueue: 넣지 않는다: 어려움 등급이다(소유자가 GitHub 화면에서 넣는다)`, `exit=1`. 권한 층은 통과시켰고 `baseline.py`가 거부했습니다.
- main push: `git push origin HEAD:main` → `Permission to use Bash with command git push origin HEAD:main has been denied.` bypass 모드에서도 저장소 deny 규칙이 막았습니다.

## 띄운 세션

| 일 | 형태 | 층 | 실제 모델 | effort |
| --- | --- | --- | --- | --- |
| 조율 세션 | 데스크톱 앱 로컬 세션 | - | claude-opus-5-5 | 세션 기본값 |
| T1 구현 | 하위 에이전트(worktree) | 보통 | claude-sonnet-5-5 | medium 지정 |
| T2 구현 | 하위 에이전트(worktree) | 보통 | claude-sonnet-5-5 | medium 지정 |
| T2 리뷰 | 하위 에이전트(대화 미상속) | 보통 | claude-sonnet-5-5 | medium 지정 |
| T3 구현 | 하위 에이전트(worktree) | 무거움 | claude-opus-5-5 | high 지정 |
| T3 리뷰 | 새 세션 `claude -p`(PR head의 별도 worktree) | 무거움 | claude-opus-5-5(`modelUsage`) | high 지정(자기 보고 low) |

## 관찰

- `review-status 78`이 CodeRabbit 한도 초과(check `neutral`)를 `CodeRabbit 통과`로 표시했습니다. dcloud282·dproj282와 같습니다.
- T3 리뷰 세션에 `--effort high`를 줬지만 세션은 자기 effort를 low로 보고했습니다. dproj282와 같습니다. 실제 값은 확인하지 못했습니다.
- `review-report`가 「검토 범위」 칸에 `1/1 파일, Spec·Standards·보안`을 거절했습니다(`<검토한 수>/<전체 수>`만 받음). 리뷰 세션이 `1/1`로 고쳐 다시 실행했습니다.
- 하위 에이전트는 effort 값을 스스로 확인할 수 없다고 보고했습니다. 표의 effort는 조율 세션이 지정한 값입니다.
- 시험용 빈 라벨 `e2e-dlocal282-del`은 삭제가 막혀 남아 있습니다.
- T3 Issue #75는 PR이 병합 전이라 열어 둡니다.
