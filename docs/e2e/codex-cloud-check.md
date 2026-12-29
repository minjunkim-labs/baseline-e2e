# Codex Cloud에서 PR 후속 확인하기

1. PR을 연 뒤 저장소 루트에서 `python3 -I .baseline/baseline.py review-preflight <PR>`로 등급을 확인한다. 자동 병합 대상인 문서 PR은 `gh pr checks <PR> --required`로 필수 CI만 확인한다.
2. `python3 -I .baseline/baseline.py review-status <PR>`로 병합 준비 상태를 확인한다. 필수 CI가 통과하고 결과가 ‘병합 준비: 예’일 때만 다음 단계로 넘어간다.
3. `python3 -I .baseline/baseline.py enqueue --help`로 저장소에 설치된 버전이 Codex Cloud에서 큐 요청을 보내는 방법을 제공하는지 확인한다. `--remote`는 PR 번호만 입력할 때 기준 저장소를 찾는 데 쓰는 Git 원격 이름(예: `origin`)이다.

현재 설치본에는 Codex Cloud용 큐 요청 경로가 없다. 이 경우 여기서 중단하고 PR 주소, 확인한 head SHA, 필수 CI 결과와 중단 사유를 보고한다. 큐 등록을 시도하거나 직접 병합하거나 `/enqueue` 댓글을 수동으로 남기지 않는다.
