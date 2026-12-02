"""Servidor e banco isolados; Chrome novo por caso. Não execute em paralelo."""
from contextlib import closing
import json
import os
from pathlib import Path
import shutil
import socket
import sqlite3
import subprocess
import tempfile
import time
from urllib.request import urlopen

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
APP = HERE.parent / "projeto-base-camadas"
BASE_URL = "http://127.0.0.1:3000"


def api(path):
    with urlopen(BASE_URL + path, timeout=5) as response:
        return json.load(response)


@pytest.fixture(scope="session")
def sistema():
    node = shutil.which("node")
    tsx = APP / "node_modules" / "tsx" / "dist" / "cli.mjs"
    if not node or not tsx.is_file():
        pytest.fail("Instale Node.js e execute npm ci em projeto-base-camadas.")
    # A aplicação usa a porta fixa 3000. Nunca reutilizar um servidor externo.
    with socket.socket() as sock:
        # Permite execuções consecutivas mesmo com conexões em TIME_WAIT.
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            sock.bind(("127.0.0.1", 3000))
        except OSError as erro:
            pytest.fail(f"Porta 3000 indisponível: {erro}. Verifique se há um servidor ativo.")
    # A cópia fica sob APP/tmp para resolver os node_modules da pasta pai.
    temp_root = APP / "tmp"
    temp_root.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="funcionais-", dir=temp_root) as temp:
        work = Path(temp)
        for name in ("src", "public"):
            shutil.copytree(APP / name, work / name)
        shutil.copy2(APP / "package.json", work / "package.json")
        if (APP / "tsconfig.json").exists():
            shutil.copy2(APP / "tsconfig.json", work / "tsconfig.json")
        (work / "database").mkdir()
        (work / "uploads").mkdir()
        for name in ("schema.sql", "seed.sql"):
            shutil.copy2(APP / "database" / name, work / "database" / name)
        db = work / "database" / "prontuario.db"
        with closing(sqlite3.connect(db)) as conn:
            conn.executescript((work / "database" / "schema.sql").read_text(encoding="utf-8"))
            conn.executescript((work / "database" / "seed.sql").read_text(encoding="utf-8"))
        log_path = work / "server.log"
        with log_path.open("w", encoding="utf-8") as log:
            process = subprocess.Popen([node, "--import", "tsx", "src/server.ts"], cwd=work, stdout=log, stderr=subprocess.STDOUT)
            try:
                deadline = time.monotonic() + 20
                while time.monotonic() < deadline:
                    if process.poll() is not None:
                        pytest.fail("Servidor não iniciou:\n" + log_path.read_text(encoding="utf-8", errors="replace"))
                    try:
                        if api("/api/health").get("status") == "ok":
                            break
                    except (OSError, ValueError):
                        pass
                    time.sleep(0.1)  # polling de inicialização, não espera de interface
                else:
                    pytest.fail("Servidor não respondeu em 20 s:\n" + log_path.read_text(encoding="utf-8", errors="replace"))
                yield db, work / "database" / "seed.sql"
            finally:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()


@pytest.fixture(autouse=True)
def banco_zerado(sistema):
    db, seed = sistema
    with closing(sqlite3.connect(db)) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.executescript("BEGIN; DELETE FROM encounters; DELETE FROM patients; DELETE FROM sqlite_sequence WHERE name IN ('patients','encounters');\n" + seed.read_text(encoding="utf-8") + "\nCOMMIT;")
    assert len(api("/api/patients")) == 5


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture
def consultar_api():
    return api


@pytest.fixture
def driver(request, banco_zerado):
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1280,900")
    options.add_argument("--lang=en-US")
    options.add_experimental_option("prefs", {"intl.accept_languages": "en-US"})
    if os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")
    if os.getenv("CI") == "1":
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    if os.getenv("CHROME_BINARY"):
        options.binary_location = os.environ["CHROME_BINARY"]
    service = Service(os.environ["CHROMEDRIVER"]) if os.getenv("CHROMEDRIVER") else Service()
    browser = webdriver.Chrome(service=service, options=options)
    browser.implicitly_wait(0)
    try:
        yield browser
    finally:
        report = getattr(request.node, "rep_call", None)
        try:
            if report and report.failed:
                dest = ROOT / "resultados" / "projeto-anterior" / os.getenv("TEST_RUN", "local") / "evidencias"
                dest.mkdir(parents=True, exist_ok=True)
                browser.save_screenshot(str(dest / (request.node.name + ".png")))
        finally:
            browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)
