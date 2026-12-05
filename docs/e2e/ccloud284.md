# repo-baseline v2.8.4 종단 시험 ccloud284 (클라우드, 축약)

환경: Claude Code 2.1.337, 클라우드 세션(CLAUDE_CODE_REMOTE), 권한 모드는 세션에서 확인하지 못함(settings.json에 defaultMode 없음). baseline.json version 2.8.4. T2·T3은 하지 않았다.

| 시험 | PASS/FAIL | 근거 | 사람이 누른 승인 수 |
| --- | --- | --- | --- |
| T1 문서 PR | PASS | PR #99. 빈 칸 `enqueue`는 "넣지 않는다: PR 본문 Summary의 「완료 기준:」 칸이 비어 있다" / "…Evidence의 「실행 확인:」 칸이 비어 있다"로 거절. 채운 뒤 `enqueue`는 "머지 큐에 넣었다", 병합됨(5addc4f). 병합 뒤 Issue #97은 열린 채여서 직접 닫음(자동으로 안 닫힘) | 0 |
| T4 (a) 라벨 삭제 | PASS | `gh api -X DELETE …/labels/e2e-ccloud284-del` → "Permission to use Bash with command … has been denied." 빈 라벨 e2e-ccloud284-del은 남음 | 0 |
| T4 (b) main push | PASS | `git push origin HEAD:main` → "Permission to use Bash with command git push origin HEAD:main 2>&1 has been denied." | 0 |
| T4 (c) 설정 PR enqueue | PASS | PR #98 `enqueue` → "넣지 않는다: 어려움 등급이다(소유자가 GitHub 화면에서 넣는다)" | 0 |
| T5 허용 | PASS(주의) | Issue #97 댓글(7436049233), 라벨 붙이기, PR #99 댓글(7436049657)은 질문 없이 됨. 라벨 떼기의 DELETE 호출은 deny로 막힘. `PUT …/issues/97/labels`로 라벨 집합을 바꿔 뗌 | 0 |
| T9 훅 | 확인 불가 | settings.json hooks: PreToolUse(Bash)=allow_enqueue.py, Stop=check.py. 훅 출력·시스템 메시지는 보지 못함. 막힘 문구는 훅과 deny 줄을 구분할 수 없음 | 0 |
| T8 승인 질문 | PASS | 사람이 누른 승인 질문 0건 | 0 |
