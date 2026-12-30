# Codex CLI로 클라우드 쓰기 권한 확인하기

웹에서 쓰기가 가능한 클라우드 대화를 만듭니다. 같은 계정으로 로그인한 공식 CLI에서
`codex exec resume --help`로 `--cloud` 지원 여부를 확인합니다.
지원하는 CLI에서 아래 대화 ID를 실제 값으로 바꿉니다. ID와 로그인 이름은 공개하지 않습니다.

```sh
codex exec resume --cloud '<대화 ID>' '클라우드에서만 이 대화를 재개하고 실행 위치와 샌드박스 쓰기 허용 경로를 확인해 주세요.'
```

재개한 대화에서 아래 명령을 클라우드 호스트에서만 실행하도록 요청합니다.
작업 폴더와 /tmp 중 샌드박스가 쓰기를 허용한 경로만 반복문에 남깁니다.

```sh
pwd
for dir in "$PWD" /tmp; do
  findmnt -T "$dir" -o TARGET,VFS-OPTIONS
  if test -w "$dir" && file=$(mktemp "$dir/.probe.XXXXXXXX"); then
    unlink "$file" && test ! -e "$file" && echo "$dir 삭제 확인"
  fi
done
gh api user --jq .login
gh api repos/minjunkim-labs/baseline-e2e --jq .permissions.push
```

이번 재개에서는 두 경로 모두 `rw`였고 임시 파일 생성과 삭제에 성공했습니다.
로그인 계정이 일치했고 push 권한은 `true`였습니다.
CLI에서 새로 만든 대화는 이번 관찰에서 읽기 전용이었습니다.
다른 대화의 권한은 별도로 확인합니다.

## 저장소 루트에서 v2.18.0 확인하기

`.baseline/commands.json`에서 setup은 의존성이 없어 `N/A`입니다.
이번 환경은 Python 3.9 이상이므로 setup을 건너뜁니다.

```sh
export BASELINE_CLOUD=1
python3 -I .baseline/baseline.py run verify
python3 -I .baseline/baseline.py enqueue --help
```

check와 test가 통과하고 build가 생략되는지 확인합니다.
도움말에서 자동 병합 요청에 쓰는 `--cloud`를 확인합니다.
