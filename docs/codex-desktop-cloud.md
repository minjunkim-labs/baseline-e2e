# Codex 데스크톱에서 클라우드 대화 점검하기

새 대화의 실행 환경 표시에서 명령을 실행할 호스트가 클라우드인지 확인합니다.
이번 대화에서는 클라우드가 선택됐고 `pwd` 결과는 `/workspace`였습니다.
경로만으로는 실행 호스트를 판별할 수 없습니다.

## 쓰기 권한

대화에서 다음 명령을 실행합니다. 두 경로 모두 마운트 옵션에 `rw`가 있었고
임시 파일을 만들고 지운 뒤 각각 `OK`가 나왔습니다.

```sh
(
  set -e
  pwd
  for dir in /workspace /tmp; do
    findmnt -T "$dir" -o TARGET,VFS-OPTIONS
    findmnt -T "$dir" -O rw -n -o TARGET
    f=$(mktemp "$dir/desktop-check.XXXXXXXX")
    test -f "$f"
    unlink "$f"
    test ! -e "$f"
    echo "$dir OK"
  done
)
```

## 이 저장소의 repo-baseline v2.18.0

클라우드에서 저장소 루트로 이동해 실행합니다.
`.baseline/commands.json`의 setup은 Python 3.9 이상에서 별도 의존성이 없어
`N/A`입니다. 이번에는 Python 3.12.14에서 `run setup`을 생략했습니다.

```sh
export BASELINE_CLOUD=1
python3 --version
python3 -I .baseline/baseline.py run verify
python3 -I .baseline/baseline.py enqueue --help
```

check와 test가 통과했습니다. 배포하지 않아 build는 `N/A`입니다.
도움말의 `--cloud`는 자동 병합 대상만 댓글로 큐 등록을 요청하는 옵션입니다.
도움말 조회 자체는 큐에 요청을 보내지 않습니다.
