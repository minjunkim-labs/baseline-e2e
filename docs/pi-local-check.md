# Pi로 로컬 macOS에서 저장소 점검하기

저장소 루트에서 시작합니다. 로컬 실행이므로 `BASELINE_CLOUD`를 설정하지 않습니다.

## 작업 전 확인

```sh
git status -sb
git rev-parse HEAD origin/main
git ls-remote origin refs/heads/main
gh issue list --state open --limit 100
gh pr list --state open --limit 100
```

새 작업 브랜치에 미반영 변경이 없고 `HEAD`, `origin/main`, 원격 `main`의 SHA가 모두 같은지 확인합니다.
열린 Issue와 PR에서 같은 작업을 찾으면 새로 시작하지 않습니다. 목록이 100개면 나머지도 확인합니다.

## 판과 검사 결과 확인

`.baseline/baseline.json`의 `version`은 `2.18.0`입니다.
`.baseline/commands.json`에 따르면 Python 3.9 이상에서는 별도 의존성이 없어 `setup`이 필요 없습니다.

```sh
python3 --version
python3 -I .baseline/baseline.py run verify
```

`check`와 `test`가 차례로 통과하고 명령이 종료 코드 0으로 끝나면 정상입니다.
배포하지 않으므로 `build`는 `N/A`입니다.

## PR을 연 뒤

다음 순서로 진행합니다. PR을 열기 전에는 각 명령의 도움말만 확인했습니다. 실제 PR 처리 결과는 확인하지 않음.

1. `review-preflight`에 PR 번호를 넣어 등급을 확인합니다. 소유자 병합이면 자동 병합 절차를 중단하고 `AGENTS.md`의 보안 리뷰 절차를 따릅니다.
2. `review-status`에 같은 번호를 넣어 필수 CI와 병합 준비 여부를 확인합니다.
3. 자동 병합 등급이고 병합 준비가 됐을 때만 `enqueue`에 PR 번호와 리뷰한 head의 40자 SHA를 차례로 넣습니다. 로컬에서는 `--cloud`를 붙이지 않습니다.

```sh
python3 -I .baseline/baseline.py review-preflight --help
python3 -I .baseline/baseline.py review-status --help
python3 -I .baseline/baseline.py enqueue --help
```
