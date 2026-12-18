"""WebUI app-factory and access-policy contracts."""

import os
import subprocess
import sys
from importlib import import_module
from pathlib import Path


def test_web_package_help_starts_without_runtime_warning():
    result = subprocess.run(
        [sys.executable, "-W", "error::RuntimeWarning", "-m", "xduclassvideodownloader.web", "--help"],
        cwd=Path(__file__).resolve().parents[1],
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        stdout=subprocess.PIPE,
        check=True,
        timeout=30,
    )
    assert b"--strict-port" in result.stdout


def test_create_app_serves_index(monkeypatch, tmp_path):
    access = import_module("xduclassvideodownloader.web.access")
    app_module = import_module("xduclassvideodownloader.web.app")
    monkeypatch.setattr(access, "AUTH_CONFIG_FILE", str(tmp_path / "auth.ini"))

    response = app_module.create_app({"TESTING": True}).test_client().get("/")

    assert response.status_code == 200
    assert b"XDUClassVideoDownloader" in response.data


def test_disallowed_client_is_403(monkeypatch, tmp_path):
    access = import_module("xduclassvideodownloader.web.access")
    app_module = import_module("xduclassvideodownloader.web.app")
    config_module = import_module("xduclassvideodownloader.core.config")
    auth_file = tmp_path / "auth.ini"
    config = config_module.CaseSensitiveConfigParser()
    config["WEBUI"] = {"allowed_clients": "192.0.2.0/24"}
    config_module.safe_write_config(config, str(auth_file))
    monkeypatch.setattr(access, "AUTH_CONFIG_FILE", str(auth_file))

    response = app_module.create_app({"TESTING": True}).test_client().get(
        "/api/app/info", environ_base={"REMOTE_ADDR": "127.0.0.1"}
    )

    assert response.status_code == 403


def test_webui_port_selection(monkeypatch):
    import pytest

    module = import_module("xduclassvideodownloader.web.app")
    monkeypatch.setattr(module, "_is_port_available", lambda host, port: port == 5051)
    assert module._find_available_port("0.0.0.0", 5050) == 5051
    assert module._find_available_port("0.0.0.0", 5051, strict_port=True) == 5051
    with pytest.raises(RuntimeError, match="5050"):
        module._find_available_port("0.0.0.0", 5050, strict_port=True)
