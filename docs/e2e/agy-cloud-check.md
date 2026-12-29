# agy 원격 문서 PR의 실행 근거와 병합 조건

agy 원격 Linux 세션에서 문서 PR을 작성하고 검증할 때 확인해야 할 실행 근거, CI와 머지 큐의 구분, 큐 요청 중단 조건을 정리한다.

## 1. 원격 실행 호스트와 head 일치 확인

| 확인할 것 | 명령 | 확인 기준 |
| --- | --- | --- |
| 실행 호스트 OS | `uname -srm` | 원격 `Linux`다 (`Darwin`(macOS)이면 중단한다) |
| 저장소 원격 주소 | `git remote get-url origin` | 대상 저장소와 일치한다 |
| 브랜치·`HEAD` SHA | `git rev-parse --abbrev-ref HEAD && git rev-parse HEAD` | 작업 브랜치와 40자 `HEAD` SHA가 일치한다 |
| PR head 일치 | `gh api repos/<소유자>/<저장소>/pulls/<PR> --jq '.head.sha'` | 로컬 `HEAD` SHA와 같다 |

- 저장소·브랜치·`HEAD`가 어긋나거나 쓰기 결과가 불분명하면 중복 실행하지 않고 원격 상태부터 조회한다.
- 비밀값, 토큰 원문, 비공개 세션 ID는 로그나 PR 본문에 남기지 않는다.

## 2. CI와 병합 큐 구분

- PR 필수 CI 통과는 현재 PR head의 검사 통과일 뿐 병합 완료가 아니다.
- `python3 -I .baseline/baseline.py review-preflight <PR>`로 등급을 확인하고, `python3 -I .baseline/baseline.py review-status <PR>`에서 `병합 준비: 예`와 큐 투입 주체를 확인한다.
- 머지 큐는 최신 `main` 위에서 필수 CI를 다시 실행한 뒤 squash 병합한다. 큐 투입이나 PR 닫힘만으로 병합을 단정하지 않고 `merged`가 `true`인지, 연결 Issue 종료와 원격 브랜치 정리를 각각 확인한다([cloud-doc-check](cloud-doc-check.md)).

## 3. 설치 버전 미지원 큐 요청의 중단 조건

- `python3 -I .baseline/baseline.py enqueue --help` 출력에 `--cloud`가 없으면 설치본이 클라우드 큐 요청(`--cloud`·`BASELINE_CLOUD`)을 지원하지 않는다.
- 이 경우 아래 동작을 실행하지 않고 중단한다.
  - `enqueue` 실행 및 `BASELINE_CLOUD` 설정
  - `gh pr merge` 등 머지 큐를 우회하는 직접 병합
  - 브랜치 보호·저장소·CI 설정 변경
  - 상태 확인용 예약·리마인더 생성
- PR 생성, `review-preflight`, 필요한 독립 리뷰와 `review-report`, `review-status` 및 필수 CI 통과 확인까지만 마치고 결과를 보고한다.
