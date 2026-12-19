"""Shared fixtures for UI (Playwright) and API (requests / Playwright APIRequestContext) tests."""
import os
import shutil
import subprocess
import sys
import time
import uuid
from pathlib import Path
from typing import cast

import allure
import pytest
import requests
from pytest_playwright.pytest_playwright import page

from pages.login_page import LoginPage
from utils.logger import get_logger

log = get_logger("test")

ROOT = Path(__file__).parent
BASE_URL = os.getenv("BASE_URL", "http://localhost:5001")
ADMIN = {"username": "admin", "password": "Admin@123"}


# ---------- helpers ----------
def _is_up(url: str) -> bool:
    try:
        return requests.get(f"{url}/api/health", timeout=2).status_code == 200
    except requests.RequestException:
        return False


class ApiClient:
    """Thin wrapper around requests.Session so tests stay short and readable."""

    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.token = None

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        headers = kwargs.pop("headers", {}) or {}
        if self.token:
            headers.setdefault("Authorization", f"Bearer {self.token}")
        log.info("API %s %s | body=%s", method, path, kwargs.get("json") or kwargs.get("params"))
        resp = self.session.request(method, f"{self.base_url}{path}",
                                    headers=headers, timeout=10, **kwargs)
        log.info("API response: %s (%.0f ms)", resp.status_code, resp.elapsed.total_seconds() * 1000)
        return resp

    def get(self, path, **kw):    return self.request("GET", path, **kw)
    def post(self, path, **kw):   return self.request("POST", path, **kw)
    def put(self, path, **kw):    return self.request("PUT", path, **kw)
    def patch(self, path, **kw):  return self.request("PATCH", path, **kw)
    def delete(self, path, **kw): return self.request("DELETE", path, **kw)

    def login(self, username=ADMIN["username"], password=ADMIN["password"]) -> str:
        r = self.post("/api/login", json={"username": username, "password": password})
        r.raise_for_status()
        self.token = r.json()["token"]
        return self.token


# ---------- session level ----------
@pytest.fixture(scope="session")
def base_url() -> str:
    """Overrides pytest-playwright's base_url so page.goto("/") works."""
    return BASE_URL


@pytest.fixture(scope="session", autouse=True)
def app_server(base_url):
    """Start app.py automatically if it is not already running."""
    if _is_up(base_url):
        yield
        return
    proc = subprocess.Popen([sys.executable, "app.py"], cwd=ROOT,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(30):
        if _is_up(base_url):
            break
        time.sleep(0.5)
    else:
        proc.terminate()
        pytest.exit("Could not start the app on " + base_url, returncode=1)
    yield
    proc.terminate()


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1366, "height": 900}}


# ---------- per test ----------
@pytest.fixture(autouse=True)
def reset_data(app_server, base_url):
    """Every test starts with the 3 seed users and no tokens."""
    requests.post(f"{base_url}/api/reset", timeout=5)


@pytest.fixture
def api(base_url) -> ApiClient:
    """Unauthenticated API client."""
    return ApiClient(base_url)


@pytest.fixture
def auth_api(base_url) -> ApiClient:
    """API client already logged in as admin."""
    client = ApiClient(base_url)
    client.login()
    return client


@pytest.fixture
def user_payload():
    """Factory for a valid user body with a unique email. Override fields as needed."""
    def make(**overrides):
        body = {"name": "Test User", "email": f"user_{uuid.uuid4().hex[:8]}@example.com", "age": 28}
        body.update(overrides)
        return body
    return make


@pytest.fixture
def pw_api(playwright, base_url):
    """Playwright's own APIRequestContext (alternative to requests)."""
    ctx = playwright.request.new_context(base_url=base_url)
    yield ctx
    ctx.dispose()


@pytest.fixture
def home(page, base_url):
    """Browser page already opened on the practice lab home page."""
    page.goto(base_url)
    return page


# ---------- auto markers: tests/ui -> ui, tests/api -> api ----------
def pytest_collection_modifyitems(items):
    for item in items:
        p = str(item.fspath)
        if f"{os.sep}ui{os.sep}" in p:
            item.add_marker(pytest.mark.ui)
        elif f"{os.sep}api{os.sep}" in p:
            item.add_marker(pytest.mark.api)


# ---------- logging per test ----------
@pytest.fixture(autouse=True)
def log_test(request):
    log.info("===== START: %s =====",request.node.name)
    yield
    log.info("===== END: %s =====",request.node.name)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        if rep.passed:
            log.info("RESULT: PASSED")
        elif rep.failed:
            last = rep.longreprtext.strip().splitlines()[-1] if rep.longreprtext else ""
            log.error("RESULT: FAILED | %s", last)
    elif rep.skipped:
        log.warning("RESULT: SKIPPED")

@pytest.fixture(autouse=True)
def setup_teardown(page):
    # ---------- SETUP: runs before every UI test ----------
    log.info("Setup: opening login page")
    LoginPage(page).open()

    yield  # ---------- the test runs here ----------

    # ---------- TEARDOWN: runs after every UI test, even if it failed ----------
    log.info("Teardown: clearing cookies and browser storage")
    page.context.clear_cookies()
    try:
        page.evaluate("localStorage.clear(); sessionStorage.clear()")
    except Exception:
        pass


# ---------- Allure reporting ----------
@pytest.fixture(autouse=True)
def allure_labels(request):
    """Groups tests in the report: Feature = UI or API."""
    allure.dynamic.feature("UI" if request.node.get_closest_marker("ui") else "API")


@pytest.fixture(autouse=True)
def allure_attach_on_failure(request):
    """On failure attach screenshot, page URL and page HTML to the Allure report."""
    page = request.getfixturevalue("page") if "page" in request.fixturenames else None
    yield
    rep = getattr(request.node, "rep_call", None)
    if page and rep and rep.failed:
        try:
            allure.attach(page.screenshot(full_page=True), name="Screenshot on failure",
                          attachment_type=allure.attachment_type.PNG)
            allure.attach(page.url, name="Page URL", attachment_type=allure.attachment_type.TEXT)
            allure.attach(page.content(), name="Page HTML", attachment_type=allure.attachment_type.HTML)
        except Exception as exc:   # page may already be closed
            log.warning("Could not attach artifacts: %s", exc)


@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session, exitstatus):
    """After ALL tests (pass or fail): generate the Allure HTML report. Always prints a status line."""
    tr = session.config.pluginmanager.get_plugin("terminalreporter")
    say = tr.write_line if tr else print
    if hasattr(session.config, "workerinput"):          # skip pytest-xdist workers
        return

    results = session.config.getoption("allure_report_dir", None)
    if not results:
        say("[Allure] Not generated: no results folder. Add --alluredir=reports/allure-results to addopts in pytest.ini")
        return
    results = Path(results).resolve()
    report = results.parent / "allure-report"
    if not any(results.glob("*-result.json")):
        say(f"[Allure] Not generated: no result files found in {results}")
        return
    (results / "environment.properties").write_text(
        f"Base_URL={BASE_URL}\nPython={sys.version.split()[0]}\nFramework=Playwright + Pytest\n")

    allure_cli = (shutil.which("allure")
                  or next((p for p in ("/opt/homebrew/bin/allure", "/usr/local/bin/allure") if Path(p).exists()), None))
    if not allure_cli:
        say("[Allure] Not generated: 'allure' command not found. Run: brew install allure")
        return

    if (report / "history").exists():                   # keeps trend graphs between runs
        shutil.copytree(report / "history", results / "history", dirs_exist_ok=True)
    run = subprocess.run([allure_cli, "generate", str(results), "-o", str(report), "--clean"],
                         capture_output=True, text=True)
    if run.returncode != 0:
        say(f"[Allure] Generation failed: {run.stderr.strip() or run.stdout.strip()}")
        return
    say(f"[Allure] Report generated: {report / 'index.html'}  ->  view with: allure open {report}")
    if os.getenv("OPEN_REPORT") == "1":
        subprocess.Popen([allure_cli, "open", str(report)])