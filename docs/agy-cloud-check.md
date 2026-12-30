# agy 클라우드 실행 환경 점검법

`baseline-e2e`(repo-baseline `v2.18.0`)를 클라우드 Linux 환경에서 점검할 때의 초기화 순서, 검증 명령, 브라우저 QA 절차를 정리합니다.

## 1. 프로젝트와 저장소 초기화 순서

1. 저장소 최신 상태 확인: 원격 `main`을 가져와 로컬 `main` 및 작업 트리 무변경을 확인합니다.
   ```bash
   git fetch origin --prune
   git status --short --branch
   git rev-parse HEAD origin/main
   ```
2. 중복 작업과 규칙 확인: 열린 Issue·PR에서 같은 작업이 있는지 조회하고 `AGENTS.md`, `.baseline/commands.json`, `.mise.toml`을 읽습니다.
   ```bash
   gh pr list --state open
   gh issue list --state open
   ```
3. 프로젝트 `setup` 필요 여부 확인: `.baseline/commands.json`의 `setup` 항목과 `.mise.toml`의 `[tools]`를 먼저 확인합니다. 의존성이나 고정 툴체인이 있을 때만 `BASELINE_CLOUD=1 python3 -I .baseline/baseline.py run setup`을 실행합니다.
4. 작업 브랜치 생성: 최신 `origin/main`에서 작업 브랜치를 분기하고, 클라우드 세션의 검증 명령 실행 시 명령 단위로 `BASELINE_CLOUD=1`을 지정합니다.

## 2. v2.18.0 기준 `setup`, `run verify`, `enqueue --cloud` 점검

### `setup` 필요 여부
- 버전 확인: `.baseline/baseline.json`의 `version`과 `.baseline/baseline.py`의 `VERSION`이 `2.18.0`인지 확인합니다.
  ```bash
  jq -r .version .baseline/baseline.json
  ```
- `setup` 판단: `baseline-e2e`는 `.baseline/commands.json`의 `setup`이 `N/A: 의존성이 없다(Python 3.9 이상)`이고 `.mise.toml`의 `[tools]`가 비어 있습니다.
- 따라서 클라우드 환경에 `mise`가 없어도 Python 3.9 이상이 있으면 별도 `setup` 없이 바로 검증을 실행할 수 있습니다.

### `run verify` 확인
- `check`, `test`, `build`를 한 번에 검증합니다.
  ```bash
  BASELINE_CLOUD=1 python3 -I .baseline/baseline.py run verify
  ```
- 정상 기준은 종료 코드 `0`이며, `check: 통과`, `unittest` 전체 통과(`OK`), `run: build은 N/A: 배포하지 않는다`가 출력되어야 합니다.

### `enqueue --help`의 `--cloud` 지원 확인
- 설치된 `baseline.py`가 클라우드 큐 요청을 지원하는지 확인합니다.
  ```bash
  python3 -I .baseline/baseline.py enqueue --help
  ```
- 출력에 `--cloud` 옵션(`자동 병합만 enqueue workflow에 댓글로 요청한다(BASELINE_CLOUD가 비어 있지 않아도 같다)`)이 있어야 합니다.
- PR을 연 뒤 `AGENTS.md`의 `상시 지시`, `review-preflight <PR>`의 자동 병합 등급, 필수 CI 통과, `review-status <PR>`의 `병합 준비: 예`를 확인한 다음 최신 검증 HEAD SHA로 한 번만 요청합니다.
  ```bash
  BASELINE_CLOUD=1 python3 -I .baseline/baseline.py enqueue <PR> <40자 SHA> --cloud
  ```
- 소유자 병합 등급이거나 `--cloud` 옵션이 없으면 큐에 넣지 않고 중단합니다. 클라우드에서 지목 병합(`--owner-instructed`)은 금지합니다.

## 3. 사용 가능한 브라우저 QA 점검법

### 우선순위와 진단 순서
- 클릭·입력·화면 탐색은 `클라우드 내장 브라우저 → Playwright` 순서로 진행합니다.
- 반복 QA·E2E는 기존 테스트 또는 클라우드 Playwright Chromium을 사용합니다.
- 문제 진단은 `trace → 콘솔·네트워크 → 클라우드 DevTools` 순서로 확인합니다.
- 승인 대기나 거절, 차단 응답이 발생하면 다른 도구나 경로로 우회하지 않고 해당 접근만 중단합니다.

### 가용성 확인(설치 없이 확인)
```bash
command -v playwright && playwright --version
python3 -c 'import importlib.util; print(importlib.util.find_spec("playwright") is not None)'
```
- 클라우드 환경에서는 내장 브라우저와 Python `playwright`(번들 Chromium 및 시스템 Chrome 포함)를 별도 설치 없이 확인할 수 있습니다.

### 최소 정적 버튼 페이지 재현 절차
1. 저장소 밖 임시 디렉터리에 버튼 클릭 시 텍스트가 `READY`에서 `CLICKED`로 바뀌는 정적 `index.html`을 만듭니다.
2. 비어 있는 `127.0.0.1:<PORT>` 포트를 확인한 뒤 같은 클라우드 호스트에서 임시 HTTP 서버를 띄웁니다.
   ```bash
   python3 -m http.server <PORT> --bind 127.0.0.1 --directory <임시 디렉터리>
   ```
3. 클라우드 내장 브라우저로 `http://localhost:<PORT>/`에 1회 접속해 클릭 전(`READY`)과 클릭 후(`CLICKED`) 텍스트 변경을 확인합니다.
4. 확인을 마치면 임시 HTTP 서버를 종료해 포트가 비었는지 확인하고, 임시 `index.html` 파일을 삭제합니다.
