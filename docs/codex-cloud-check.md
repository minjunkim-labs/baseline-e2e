# Codex 클라우드 점검

깨끗한 `main`의 저장소 루트에서 다음 명령을 실행합니다. 두 SHA가 같으면 원격 `main`과 같은 커밋입니다.

```bash
export BASELINE_CLOUD=1
gh repo view --json nameWithOwner --jq .nameWithOwner
git ls-remote origin refs/heads/main
git rev-parse HEAD
python3 -I .baseline/baseline.py run verify
python3 -I .baseline/baseline.py enqueue --help
```

- 저장소는 `minjunkim-labs/baseline-e2e`입니다. `.baseline/baseline.json`의 버전은 `2.18.0`입니다.
- Python 3.9 이상이면 별도 setup이 필요 없습니다. `.baseline/commands.json`에서 setup과 build는 `N/A`입니다.
- `verify`에서 check와 test가 통과하는지 확인합니다. 도움말에서 `--cloud`를 확인합니다.

## 임시 버튼 클릭

Python용 Playwright와 Chromium이 설치된 같은 클라우드에서 실행합니다. 버튼을 누른 뒤 문구가 바뀌면 `OK`를 출력합니다.

```bash
python3 - <<'PY'
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from shutil import which
from tempfile import TemporaryDirectory
from threading import Thread
from playwright.sync_api import sync_playwright, expect

with TemporaryDirectory() as root, sync_playwright() as p:
    Path(root, "index.html").write_text(
        """<button onclick="this.textContent='Done'">Click</button>"""
    )
    handler = partial(SimpleHTTPRequestHandler, directory=root)
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            browser = p.chromium.launch(executable_path=which("chromium"))
            page = browser.new_page()
            page.goto(f"http://localhost:{server.server_port}/")
            button = page.get_by_role("button")
            button.click()
            expect(button).to_have_text("Done")
            browser.close()
            print("OK")
        finally:
            server.shutdown()
PY
```
