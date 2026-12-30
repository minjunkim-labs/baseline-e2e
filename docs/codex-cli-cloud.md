# Codex CLI로 클라우드 쓰기 권한 확인하기

## 웹에서 시작한 대화

웹에서 쓰기가 가능한 클라우드 대화를 만듭니다. 같은 계정으로 로그인한 공식 CLI에서
`codex exec resume --help`로 `--cloud` 지원 여부를 확인합니다.

## 웹 없이 데스크톱에서 시작한 대화

이번 시험에서는 데스크톱에서 이 저장소 전용 클라우드 대화를 열었습니다.
재개를 요청한 Mac에서 확인한 CLI 0.180.0은 `codex exec resume --cloud`를 지원했고
`codex exec fork --cloud`는 지원하지 않았습니다.

## 웹이나 수동 ID 입력 없이 기존 대화를 찾은 시험

이번 시험에서는 작업을 요청한 쪽에서 웹을 열거나 대화 ID를 직접 입력하지 않고
이 저장소 전용 대화를 찾았습니다. CLI가 일반적으로 제공하는 자동 선택 기능은 아닙니다.

- 재개 전에 로컬 `main`에 미반영 변경이 없고 HEAD가 원격 `main`의 SHA와 일치하는지 확인합니다.
- 제목이나 `--last`만 믿지 않습니다. 전용 대화가 `Ready` 상태이고 실제 대화 ID와 쓰기 권한이
  미리 확인한 대상과 일치할 때만 재개합니다. 개인 설정, 식별자, 경로는 공개하지 않습니다.
- CLI 연결이 끊기면 기존 작업의 진행 상태와 관련 PR을 확인하기 전까지 요청을 다시 보내지 않습니다.

## 두 경로의 공통 점검

[웹 → CLI 문서 PR #176](https://github.com/minjunkim-labs/baseline-e2e/pull/176)과
[데스크톱 → CLI 문서 PR #179](https://github.com/minjunkim-labs/baseline-e2e/pull/179)에서
각각 한 번씩 관찰한 결과입니다. 다른 기기나 대화에서도 같은 권한이 주어진다고 단정할 수 없습니다.

어느 경로든 이전 실행이 끝났고 자동 재개 예약이나 대기가 남지 않았는지 먼저 확인합니다.
대화를 연 Codex 계정과 CLI 계정이 같아야 합니다. 재개를 요청할 기기에서
`codex --version`으로 버전을 확인하고 `codex exec resume --help`에 `--cloud`가 있는지 봅니다.
확실하지 않으면 재개하지 않습니다. 대화 ID와 로그인 확인 출력은 공개하지 않습니다.

지원하는 CLI에서 아래 대화 ID를 실제 값으로 바꿉니다.

```sh
codex exec resume --cloud '<대화 ID>' '클라우드에서만 이 대화를 재개하고 실행 위치와 샌드박스 쓰기 허용 경로를 확인해 주세요.'
```

재개한 클라우드 호스트에서 먼저 `pwd -P`로 시작 폴더를 기록합니다.
저장소 루트는 별도 경로일 수 있습니다. 저장소에서 `git rev-parse --show-toplevel`로
루트를 확인하고 그곳으로 이동해 변경 전에 다음을 확인합니다.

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

기록한 시작 폴더로 돌아갑니다. 샌드박스의 쓰기 허용 목록에서 시작 폴더와 `/tmp`를
각각 확인합니다. 아래 두 빈칸에 목록에서 확인한 절대 경로만 순서대로 넣습니다.
허용 여부가 불명확하면 비워 둡니다. `rw`만으로 샌드박스 허용 여부를 알 수 없습니다.

다음 예시는 두 폴더의 사전 점검을 모두 통과해야 파일을 만듭니다.
실패하면 경로와 단계를 표시하고 0이 아닌 상태로 종료합니다. 삭제에 실패하면
출력된 파일 경로를 확인합니다. 이번에 직접 만든 파일만 정리하고 승인이 거절되면 멈춥니다.

```sh
(
  allowed_start=''
  allowed_tmp=''
  fail() {
    printf '%s 단계 실패: %s\n' "$1" "$2" >&2
    exit 1
  }
  preflight() {
    dir=$1
    test "$dir" = "$2" || fail '쓰기 허용 목록' "$dir"
    opts=$(findmnt -T "$dir" -n -o VFS-OPTIONS) || fail findmnt "$dir"
    case ",$opts," in
      *,rw,*) ;;
      *) fail 'rw 확인' "$dir" ;;
    esac
    test -d "$dir" && test -w "$dir" && test -x "$dir" || fail '폴더 접근' "$dir"
  }

  start=$(pwd -P) || fail pwd "$PWD"
  preflight "$start" "$allowed_start"
  preflight /tmp "$allowed_tmp"

  for dir in "$start" /tmp; do
    file=$(mktemp "$dir/.probe.XXXXXXXX") || fail mktemp "$dir"
    unlink "$file" || fail '삭제' "$file"
    test ! -e "$file" && test ! -L "$file" || fail '삭제 확인' "$file"
    printf '%s 생성·삭제 확인\n' "$dir"
  done
)
```

이번 시험에서 CLI로 새로 연 대화는 읽기 전용(`ro`)이었습니다.
웹과 데스크톱에서 각각 시작해 CLI로 재개한 대화에서는 두 경로 모두 `rw`였습니다.
두 경로에서 직접 만든 임시 파일의 생성과 삭제를 확인했습니다.
다른 대화의 권한은 별도로 확인합니다.

## 저장소 루트에서 v2.18.0 확인하기

저장소 루트로 다시 이동합니다. 아래 명령은 미반영 변경이 없고 원격 `main`과 일치하는
신뢰할 수 있는 `main`에서만 실행합니다. 먼저 `.baseline/baseline.json`의 `version`을 확인합니다.
두 문서 PR의 기준 버전은 `2.18.0`입니다.

```sh
python3 -I -c 'import json; print(json.load(open(".baseline/baseline.json"))["version"])'
```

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

## #183 작업 브랜치 생성 경합

조정자가 같은 `main` SHA(`aa2d31f`)에서 GitHub REST API로
`refs/heads/baseline/task-183` 생성을 동시에 두 번 요청했습니다.
한 요청은 `201 Created`로 성공했고 다른 요청은 브랜치가 이미 있어 `422`로 거절됐습니다.
성공한 요청에만 해당 브랜치의 문서 작업을 맡겼습니다.

이번 실험은 GitHub의 브랜치 생성 동작을 확인했습니다.
v2.18.0 설치본의 중복 위임 방지 기능은 시험하지 않았습니다.
