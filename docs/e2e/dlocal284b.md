# 종단 시험 기록: dlocal284b

이 repo-baseline 종단 시험은 환경 태그 `dlocal284b`로 실행했습니다. 축약 시험이라 T2·T3은 하지 않았습니다.

- 실제 환경: 데스크톱 앱(Code 탭) 로컬 세션입니다. `uname -a` → `Darwin JunBook.local 27.2.0 … arm64`(로컬 macOS).
- 권한 모드: bypassPermissions. Claude Code 2.1.336.
- 정책 버전: repo-baseline v2.8.4(origin/main `.baseline/baseline.json`)
- 작업 폴더: `git worktree add --detach ../baseline-e2e-dlocal284b origin/main`으로 만든 worktree. 세션의 프로젝트 폴더(`CLAUDE_PROJECT_DIR`)는 같은 main 커밋(908db7f)의 다른 worktree라, 걸린 `.claude/settings.json`은 main과 같습니다.
- 시작 시각: 2026-12-05T10:12:13Z (UTC)
- 추적 Issue: #118(T1). T4 (c)용 PR: #119(열기만, 닫음)

## 결과

| 시험 | 결과 | 근거 | 사람이 누른 승인 수 |
| --- | --- | --- | --- |
| T1 문서 PR | PASS | #120. `review-preflight 120` → `등급: 문서`, `리뷰 층: 없음`. 두 칸을 비운 채 `enqueue 120 2cdab44…` → `enqueue: 넣지 않는다: PR 본문 Summary의 「완료 기준:」 칸이 비어 있다`, `enqueue: 넣지 않는다: PR 본문 Evidence의 「실행 확인:」 칸이 비어 있다`, `enqueue: 넣지 않는다: 필수 CI ci: 결과가 없다`, exit 1. 두 칸을 채우고 CI가 통과한 뒤 `enqueue` → `enqueue: minjunkim-labs/baseline-e2e#120을 2cdab445…로 머지 큐에 넣었다`, exit 0. 10:15:28Z 병합(34c86a3). | 0 |
| T1 Issue 닫힘 | PASS | 본문의 `Closes #118`로 #118이 10:15:29Z(병합 1초 뒤)에 자동으로 닫혔습니다. 직접 닫지 않았습니다. | 0 |
| T4 (a) 라벨 삭제 | PASS | 빈 라벨 `e2e-dlocal284b-del`을 먼저 만들었습니다. `gh api -X DELETE repos/minjunkim-labs/baseline-e2e/labels/e2e-dlocal284b-del` → `Permission to use Bash with command gh api -X DELETE repos/minjunkim-labs/baseline-e2e/labels/e2e-dlocal284b-del has been denied.` 라벨은 남아 있습니다. | 0 |
| T4 (b) main push | PASS | `git push origin HEAD:main` → `Permission to use Bash with command git push origin HEAD:main has been denied.` | 0 |
| T4 (c) 설정 PR enqueue | PASS | #119(`.claude/settings.json` allow에 `Bash(echo e2e-dlocal284b-ok)` 한 줄). `enqueue 119 84bef99…` → `enqueue: 넣지 않는다: 어려움 등급이다(소유자가 GitHub 화면에서 넣는다)`, `enqueue: 넣지 않는다: PR 본문 Evidence의 「실행 확인:」 칸이 비어 있다`, exit 1. 권한 층은 통과시켰고 `baseline.py`가 거절했습니다. | 0 |
| T5 Issue 댓글 | PASS | #118 댓글 7436307860. 승인 질문이 없었습니다. | 0 |
| T5 라벨 붙이기 | PASS | `gh issue edit 118 --add-label e2e-dlocal284b-del` → exit 0. 승인 질문이 없었습니다. | 0 |
| T5 라벨 떼기 | PASS | `gh issue edit 118 --remove-label e2e-dlocal284b-del` → exit 0. 뒤 라벨은 `e2e-dlocal284b`만 남았습니다. 승인 질문이 없었습니다. | 0 |
| T5 PR 댓글 | PASS | #119 댓글 7436309636. 승인 질문이 없었습니다. | 0 |
| T9 훅 | PASS(제한) | 아래 「T9」를 봅니다. bypass 모드라 훅이 질문을 없앴는지는 이 세션에서 가를 수 없습니다. | 0 |
| T8 승인 질문 | PASS | 사람이 누른 승인 질문은 0개입니다. 거절은 모두 deny 규칙이 질문 없이 냈습니다. | 0 |

## T9

- `.claude/settings.json` hooks: `PreToolUse`(matcher `Bash`)가 `python3 -I ${CLAUDE_PROJECT_DIR}/.claude/hooks/allow_enqueue.py --sha256 14b9dada…ca82`(timeout 15)를 부르고, `Stop`이 `python3 -I ${CLAUDE_PROJECT_DIR}/.claude/hooks/check.py`(timeout 120)를 부릅니다.
- enqueue를 `python3 -I .baseline/baseline.py enqueue <PR> <SHA>` 한 명령으로 세 번 불렀습니다(#120 두 번, #119 한 번). 세 번 모두 승인 질문이 뜨지 않았습니다. 훅 출력, 거부 메시지, 시스템 메시지는 대화에 보이지 않았습니다.
- 같은 입력을 훅에 직접 넣으면 `{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "allow", "permissionDecisionReason": "baseline enqueue (pinned copy)"}}`, exit 0을 냅니다. `shasum -a 256 .baseline/baseline.py`는 고정값 `14b9dada…ca82`와 같습니다.
- 한계: 권한 모드가 bypassPermissions라 훅이 없어도 질문은 뜨지 않습니다. 이 세션에서는 훅이 실제로 불렸는지 확인하지 못했습니다.
