import os
import time
from pathlib import Path
from subprocess import DEVNULL, Popen, TimeoutExpired
from tempfile import TemporaryDirectory
from uuid import uuid4

import pytest
import requests

from ru.hse.client.Client import Client


def wait_for_server(process):
    deadline = time.monotonic() + 20
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError("Java-сервер завершился до запуска тестов")
        try:
            response = requests.post(
                "http://127.0.0.1:7000/login",
                json={"login": str(uuid4()), "password": "test"},
                timeout=1,
            )
            if response.ok:
                return
        except requests.ConnectionError:
            time.sleep(0.1)
            continue
        except requests.Timeout:
            continue
        time.sleep(0.1)
    raise RuntimeError("Java-сервер не подготовил маршрут /login")


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self):
        if os.getenv("SERVER_URL"):
            yield
            return

        project = Path(__file__).resolve().parents[4]
        jar = project / "server" / "HomeTask04Java.jar"
        java = os.getenv("JAVA_EXECUTABLE", "java")
        with TemporaryDirectory() as work_dir:
            process = Popen(
                [java, "-jar", str(jar), "7000"],
                cwd=work_dir,
                stdin=DEVNULL,
                stdout=DEVNULL,
                stderr=DEVNULL,
            )
            try:
                wait_for_server(process)
                yield
            finally:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except TimeoutExpired:
                    process.kill()
                    process.wait()

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://127.0.0.1:7000"), None)

    def test_client_register_success(self):
        # arrange
        rand_value = uuid4().hex
        login = f"register_{rand_value}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        rand_value = uuid4().hex
        login = f"relogin_{rand_value}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)
