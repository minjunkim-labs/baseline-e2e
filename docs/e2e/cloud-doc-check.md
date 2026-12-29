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

## 병합 뒤에도 Issue가 열려 있을 때

병합을 확인한 같은 세션에서 이어서 한다. 나중에 확인하려고 예약을 따로 만들지 않는다.

1. 위 표의 명령으로 PR의 `merged`가 `true`인지 본다. `true`가 아니면 Issue를 닫지 않는다.
2. 그 PR 본문의 `Closes #<Issue>`에 적힌 Issue만 조회한다. 다른 Issue는 건드리지 않는다.
3. `state`가 이미 `closed`면 아무것도 바꾸지 않는다. `open`이고 그 PR이 Issue를 해결했으면 완료로 닫는다.

   ```sh
   gh api -X PATCH repos/<소유자>/<저장소>/issues/<Issue> -f state=closed -f state_reason=completed
   ```

4. 위 표의 Issue 종료 명령으로 다시 조회해 `state`가 `closed`, `state_reason`이 `completed`인지 본다. 아니면 정리됐다고 보고하지 않는다.
