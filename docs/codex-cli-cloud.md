# Codex CLI로 클라우드 쓰기 권한 확인하기

## 웹에서 시작한 대화

웹에서 쓰기가 가능한 클라우드 대화를 만듭니다. 같은 계정으로 로그인한 공식 CLI에서
`codex exec resume --help`로 `--cloud` 지원 여부를 확인합니다.

## 웹 없이 데스크톱에서 시작한 대화

이번 시험에서는 데스크톱에서 이 저장소 전용 클라우드 대화를 열었습니다.
기존 실행과 자동 재개 대기가 모두 끝났는지 확인합니다. 같은 Codex 계정으로 재개합니다.
재개를 요청한 기기에서 `codex --version`으로 CLI 0.180.0을 확인하고
`codex exec resume --help`에서 `--cloud`를 확인합니다.

## 두 경로의 공통 점검

지원하는 CLI에서 아래 대화 ID를 실제 값으로 바꿉니다. ID와 로그인 이름은 공개하지 않습니다.

```sh
codex exec resume --cloud '<대화 ID>' '클라우드에서만 이 대화를 재개하고 실행 위치와 샌드박스 쓰기 허용 경로를 확인해 주세요.'
```

재개한 클라우드 호스트에서 변경을 시작하기 전에 저장소 루트에서 다음을 확인합니다.

```sh
gh api user --jq .login
gh api repos/minjunkim-labs/baseline-e2e --jq .permissions.push
gh repo view --json nameWithOwner --jq .nameWithOwner
git status -sb
git rev-parse HEAD
git ls-remote origin HEAD refs/heads/main
```

기대하는 GitHub 계정과 `push=true`, 저장소 `minjunkim-labs/baseline-e2e`를 확인합니다.
이번에는 `main`에 미반영 변경이 없었고 로컬 HEAD와 원격 HEAD, 원격 main의 SHA가 같았습니다.
실행 상태나 권한, 저장소 상태가 불명확하면 조회만 합니다.
비대화형 실행에서 승인이 거절되면 멈춥니다. 거절을 우회하지 않습니다.

클라우드의 시작 폴더로 돌아갑니다. 샌드박스가 쓰기를 허용한 경로만 반복문에 남깁니다.

```sh
pwd
for dir in "$PWD" /tmp; do
  findmnt -T "$dir" -o TARGET,VFS-OPTIONS
  findmnt -T "$dir" -O rw -n -o TARGET || continue
  if test -w "$dir" && file=$(mktemp "$dir/.probe.XXXXXXXX"); then
    unlink "$file" && test ! -e "$file" && echo "$dir 삭제 확인"
  fi
done
```

이번 시험에서 CLI로 새로 연 대화는 읽기 전용(`ro`)이었습니다.
웹과 데스크톱에서 각각 시작해 CLI로 재개한 대화에서는 두 경로 모두 `rw`였습니다.
두 경로에서 직접 만든 임시 파일의 생성과 삭제를 확인했습니다.
다른 대화의 권한은 별도로 확인합니다.

## 저장소 루트에서 v2.18.0 확인하기

`.baseline/commands.json`에서 Python 3.9 이상이면 별도 의존성이 없어 setup은 `N/A`입니다.
이번 클라우드 환경에서는 Python 3.12.14로 setup을 건너뛰었습니다.
다음 명령은 클라우드 호스트에서만 실행합니다.

```sh
export BASELINE_CLOUD=1
python3 -I .baseline/baseline.py run verify
python3 -I .baseline/baseline.py enqueue --help
```

check와 test가 통과했고 build는 배포하지 않아 생략됐습니다.
도움말에서 자동 병합 요청에 쓰는 `--cloud`를 확인했습니다.
