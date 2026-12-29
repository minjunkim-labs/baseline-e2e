# 문서 PR의 병합과 후속 정리 확인

문서 PR을 머지 큐에 넣은 뒤 병합, Issue 종료, 브랜치 정리를 따로 확인한다. 하나가 됐다고 나머지도 됐다고 보지 않는다. 클라우드 세션에서는 `gh pr`과 `gh issue`가 막히므로 `gh api`(REST)와 `git`만 쓴다.

| 확인할 것 | 명령 | 됐을 때 |
| --- | --- | --- |
| PR 병합 | `gh api repos/<소유자>/<저장소>/pulls/<PR> --jq '{merged,merged_at,merge_commit_sha}'` | `merged`가 `true`다 |
| Issue 종료 | `gh api repos/<소유자>/<저장소>/issues/<Issue> --jq '{state,state_reason,closed_at}'` | `state`가 `closed`, `state_reason`이 `completed`다 |
| 브랜치 정리 | `git ls-remote --exit-code --heads origin <브랜치>` | 출력이 없고 종료 코드가 2다 |

- `enqueue`가 "머지 큐에 넣었다"고 답해도 아직 병합된 것이 아니다. 큐의 CI가 실패하면 PR이 큐에서 빠진다.
- PR 본문에 `Closes #<Issue>`가 있어도 Issue 상태를 직접 본다. 자동으로 닫히지 않은 적이 있다([ccloud284](ccloud284.md)의 T1).
- 브랜치가 남아 있으면 종료 코드가 0이다. 그 밖의 종료 코드는 조회 실패이므로 정리됐다고 보지 않는다.
