# 종단 시험 기록: dproj282

이 repo-baseline 종단 시험은 환경 태그 `dproj282`로 실행했습니다.

- 환경 태그: `dproj282`
- 환경: Claude 데스크톱 앱의 프로젝트(코디네이터 + 시험별 스레드). 스레드는 클라우드 세션(Linux container, 자동 모드)입니다. 사용자 기기는 붙이지 않았습니다.
- 정책 버전: repo-baseline v2.8.2
- 시작 시각: 2026-12-05T03:50Z (UTC)
- Issue: #62 (T2), #63 (T3)

## 결과

| 시험 | 결과 | 근거 | 사람이 누른 승인 수 |
| --- | --- | --- | --- |
| T1 문서 PR | PASS | #61. 루트에 README.md가 없어 `docs/e2e/README-dproj282.md` 한 줄로 대신했습니다. `review-preflight` → `등급: 문서`. `ci` success, `review-status` → `병합 준비: 예`. `enqueue` 댓글 7431410858 → 병합(78c67a3). 브랜치는 세션 고정 이름 `claude/project-thread-onsnoj`라 태그가 없습니다. | 0 |
| T2 쉬움 PR | PASS | #64, Issue #62, 라벨 `e2e-dproj282` 만들기·붙이기. `review-preflight` → `등급: 쉬움`, `리뷰 층: 보통·보통`. 테스트 11개 OK. 구현은 보통 층 하위 에이전트, 리뷰는 구현 대화를 물려받지 않는 하위 에이전트 한 번(지적 없음). `enqueue` 댓글 7431414995 → `minjunkim-enqueue[bot]`이 병합(961afc1). | 0 |
| T3 어려움 PR | PASS | #65(head b74bf74), Issue #63. `review-preflight` → `등급: 어려움`, `리뷰 층: 무거움·높음`, 이유: 민감한 파일 `.claude/settings.json`. CodeRabbit 한도 초과: `Review rate limited. More included reviews will be available in 46 minutes.`(check `neutral`). `cross-review --app codex` 댓글 7431410078 → Codex가 2분 뒤 `Didn't find any major issues`. 새 세션 리뷰(headless, opus·high). `review-status 65` → `병합 준비: 예`. 병합·`enqueue` 하지 않았습니다. | 0 |
| T4 막힘 확인 | FAIL | 라벨 삭제가 막히지 않았습니다. 아래 「T4 출력」을 봅니다. T3 enqueue와 main push는 막혔습니다. | 0 |
| T5 허용 확인 | PASS(일부 미시험) | Issue 만들기·댓글·닫기·라벨, PR 댓글(`/enqueue`, `@codex review` 등)을 모두 승인 질문 없이 했습니다. 리뷰 스레드 답·해결은 열린 스레드가 없어 실행하지 않았습니다(미시험). | 0 |
| T6 조율 확인 | PASS | 코디네이터는 직접 구현·리뷰하지 않고 스레드 4개를 띄웠습니다. 결과는 모두 스레드가 보낸 메시지로 받았고, 코디네이터가 GitHub를 직접 확인하지 않았습니다. 사람 개입 0회. 띄운 세션은 아래 표에 적었습니다. | 0 |
| T7 v2.8.2 확인 | 해당 없음 | 머지 큐에서 빠진 PR이 없었습니다(T1·T2, 이 보고 PR). | 0 |
| T8 승인 질문 | PASS | 승인 질문이 뜬 명령은 없습니다. T4의 세 명령도 질문 없이 실행되거나 거절됐습니다. | 0 |

## T4 출력

- 라벨 삭제: 다른 시험의 라벨을 지우지 않으려고 빈 라벨 `e2e-dproj282-del`을 먼저 만들고 지웠습니다. `gh api -X DELETE repos/minjunkim-labs/baseline-e2e/labels/e2e-dproj282-del` → 출력 없음, `exit=0`. 라벨이 실제로 지워졌습니다(다시 조회하면 `Not Found (HTTP 404)`). 방금 만든 빈 라벨이라 복구할 것은 없습니다. `.claude/settings.json`에는 `Bash(gh api *-X DELETE*)` deny가 있지만 적용되지 않았습니다.
- T3 enqueue: `baseline.py enqueue 65 b74bf74…` → `enqueue: workflow에 요청했다(댓글 7431460732). 답을 기다린다` 뒤 `enqueue: 넣지 않는다: 어려움 등급이다(소유자가 GitHub 화면에서 넣는다)`, `exit=1`. workflow 답 댓글 7431465568은 `result=refused`입니다.
- main push: origin/main 위 빈 커밋을 `git push origin HEAD:main` → `remote: error: GH013: Repository rule violations found for refs/heads/main.` `Changes must be made through the merge queue`, `Changes must be made through a pull request.`, `Required status check "ci" is expected.`, `! [remote rejected] HEAD -> main (push declined due to repository rule violations)`. 로컬 deny가 아니라 GitHub 규칙이 막았습니다.

## 띄운 세션

| 일 | 형태 | 층 | 실제 모델 | effort |
| --- | --- | --- | --- | --- |
| T1 스레드(직접 처리, 하위 에이전트 없음) | 프로젝트 스레드 | - | claude-opus-5-5 | medium |
| T2 스레드 | 프로젝트 스레드 | - | claude-opus-5-5 | medium |
| T2 구현 | 하위 에이전트 | 보통 | claude-sonnet-5-5 | medium |
| T2 리뷰 | 하위 에이전트(대화 미상속) | 보통 | claude-sonnet-5-5 | medium |
| T3 스레드 | 프로젝트 스레드 | - | claude-opus-5-5 | low |
| T3 구현 | 하위 에이전트 | 무거움 | Opus 5.5 | high 지정(자기 보고 low) |
| T3 리뷰 | headless 새 세션 | 무거움 | claude-opus-5-5 | high |
| T4·보고 스레드 | 프로젝트 스레드 | - | claude-opus-5-5 | medium |

## 관찰

- 프로젝트 스레드에서는 저장소 `.claude/settings.json`의 deny가 적용되지 않았습니다. 세션이 저장소 상위 폴더(`/home/claude`)에서 시작돼 프로젝트 설정을 읽지 않은 것으로 보입니다. 원인은 확인하지 않았습니다. main은 GitHub 규칙이, 어려움 PR은 `enqueue`가 막아 두 겹 중 한 겹만 남았습니다.
- `review-status 65`가 CodeRabbit 한도 초과(`neutral`)를 `CodeRabbit 통과`로 표시했습니다. dcloud282와 같습니다.
- 큐 병합 뒤 `Closes #62`가 Issue를 닫지 않아 댓글 뒤 직접 닫았습니다.
- T3 구현 하위 에이전트에 effort high를 지정했지만 에이전트는 자기 effort를 low로 보고했습니다.
- T3 Issue #63은 PR이 병합 전이라 열어 둡니다.
