# OpenCode로 macOS에서 로컬 점검하기

`AGENTS.md`에 따르면 구현은 같은 도구의 클라우드에서 진행합니다.
소유자가 로컬 점검을 지정한 경우에는 Mac에서 OpenCode를 실행하고
`BASELINE_CLOUD`를 설정하지 않습니다. 아래 명령은 저장소 루트에서 실행합니다.

## 새 브랜치에서 시작하기

```sh
opencode --version
git status -sb
git rev-parse HEAD origin/main
git ls-remote origin refs/heads/main
gh issue list --state open --limit 100
gh pr list --state open --limit 100
```

이번 점검에서는 `opencode v2.7.0`을 사용했습니다.
브랜치 이름 아래에 변경 파일이 없는지 확인합니다.
`git rev-parse`가 출력한 두 SHA가 모두 원격 `main`의 SHA와 같아야 최신 상태입니다.
Issue나 PR이 100개까지 표시되면 나머지도 확인합니다.
같은 작업이 있으면 기존 PR을 이어서 진행하거나 소유자에게 묻습니다.

## 검사 결과 읽기

```sh
grep '"version"' .baseline/baseline.json
cat .baseline/commands.json
python3 --version
python3 -I .baseline/baseline.py run verify
```

이 저장소의 repo-baseline 판은 `2.18.0`입니다.
Python 3.9 이상이면 별도로 설치할 의존성이 없어 `setup`을 생략합니다.
`run verify`에서 `check`와 `test`가 순서대로 통과하고 종료 코드가 0이면 정상입니다.
이 저장소는 배포하지 않으므로 `build`는 `N/A`입니다.

## PR을 연 뒤 확인할 순서

문서 작성 시점에는 네 명령의 `--help`만 확인했습니다. 실제 PR 처리 결과는 확인하지 않음.

1. `review-preflight`에 PR 번호를 넣어 등급을 확인합니다. 소유자 병합이면 자동 병합 절차를 중단합니다.
2. PR 댓글과 리뷰 스레드의 지적을 모두 판정합니다. `review-report`로 독립 리뷰 결과와 리뷰한 head를 PR의 Review 칸에 기록합니다.
3. `review-status`에서 현재 head의 필수 CI가 통과했고 병합 준비가 됐는지 확인합니다.
4. 자동 병합 등급이고 병합 준비가 끝났을 때만 `enqueue`에 PR 번호와 리뷰한 head의 40자 SHA를 차례로 넘깁니다. 로컬에서는 `--cloud`를 붙이지 않습니다.
