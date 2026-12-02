import json
import os
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import pytest
import sysinfo


def returning(output: str | None) -> Callable[..., str | None]:
    def fake_run(*_command: str) -> str | None:
        return output

    return fake_run


def test_cli_writes_utf8_when_the_default_encoding_is_ascii() -> None:
    env = os.environ | {"PYTHONIOENCODING": "ascii", "WSL_DISTRO_NAME": "測試 Distro"}
    result = subprocess.run(
        [sys.executable, Path(sysinfo.__file__), "environment"],
        capture_output=True,
        check=True,
        env=env,
        timeout=10,
    )
    environment = json.loads(result.stdout.decode())["environment"]
    assert environment["WSL_DISTRO_NAME"] == "測試 Distro"


@pytest.mark.parametrize(
    "outcome",
    [
        subprocess.CompletedProcess(["tool"], 1, b"partial", b"error"),
        subprocess.TimeoutExpired("tool", 30),
        FileNotFoundError(),
    ],
)
def test_run_returns_none_when_the_command_fails(
    monkeypatch: pytest.MonkeyPatch, outcome: object
) -> None:
    def fake_run(*_args: object, **_kwargs: object) -> object:
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome

    monkeypatch.setattr(sysinfo.subprocess, "run", fake_run)
    assert sysinfo.run("tool") is None


def test_packages_distinguish_empty_output_from_failure(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    outputs = iter(["", None, "cargo", "bun"])

    def fake_run(*_command: str) -> str | None:
        return next(outputs)

    monkeypatch.setattr(sysinfo, "run", fake_run)
    assert sysinfo.packages_section() == {
        "pixi": [],
        "uv": None,
        "cargo": ["cargo"],
        "bun": ["bun"],
    }


@pytest.mark.parametrize("output", ["not json", "", None])
def test_pixi_paths_returns_none_without_valid_json(
    monkeypatch: pytest.MonkeyPatch, output: str | None
) -> None:
    monkeypatch.setattr(sysinfo, "run", returning(output))
    assert sysinfo.pixi_paths() is None


def test_pixi_paths_extracts_paths(monkeypatch: pytest.MonkeyPatch) -> None:
    output = json.dumps(
        {"global_info": {"bin_dir": "bin", "env_dir": "envs"}, "cache_dir": "cache"}
    )
    monkeypatch.setattr(sysinfo, "run", returning(output))
    assert sysinfo.pixi_paths() == {"bin": "bin", "envs": "envs", "cache": "cache"}


def test_windows_wsl_distros_decode_utf16_and_trim(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls = []

    def fake_run(*command: str, encoding: str = "utf-8") -> str:
        calls.append((command, encoding))
        return " Ubuntu\r\n\r\n Custom Distro \r\n"

    monkeypatch.setattr(sysinfo, "PLATFORM", sysinfo.WINDOWS)
    monkeypatch.setattr(sysinfo, "run", fake_run)
    assert sysinfo.wsl_distros() == ["Ubuntu", "Custom Distro"]
    assert calls == [(("wsl", "--list", "--quiet"), "utf-16-le")]
