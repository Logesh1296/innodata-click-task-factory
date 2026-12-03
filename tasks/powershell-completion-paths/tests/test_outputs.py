import pytest

from click.core import Command
from click.shell_completion import PowerShellComplete


@pytest.mark.parametrize(
    ("words", "expected"),
    [
        (r"mycli sub C:\Users\ann\doc", r"C:\Users\ann\doc"),
        (r"mycli sub C:\Temp\\", r"C:\Temp\\"),
    ],
)
def test_powershell_preserves_windows_paths(monkeypatch, words, expected):
    monkeypatch.setenv("COMP_WORDS", words)
    monkeypatch.setenv("COMP_CWORD", "2")

    complete = PowerShellComplete(Command("x"), {}, "mycli", "_X")

    assert complete.get_completion_args() == (["sub"], expected)


def test_powershell_parses_doubled_single_quotes(monkeypatch):
    monkeypatch.setenv("COMP_WORDS", "mycli --name 'O''Brien File'")
    monkeypatch.setenv("COMP_CWORD", "2")

    complete = PowerShellComplete(Command("x"), {}, "mycli", "_X")

    assert complete.get_completion_args() == (["--name"], "O'Brien File")


def test_powershell_parses_backtick_escaped_whitespace(monkeypatch):
    monkeypatch.setenv("COMP_WORDS", "mycli --name alpha` beta")
    monkeypatch.setenv("COMP_CWORD", "2")

    complete = PowerShellComplete(Command("x"), {}, "mycli", "_X")

    assert complete.get_completion_args() == (["--name"], "alpha beta")


def test_powershell_parses_backtick_escape_inside_double_quotes(monkeypatch):
    monkeypatch.setenv("COMP_WORDS", 'mycli --name "O`"Brien File"')
    monkeypatch.setenv("COMP_CWORD", "2")

    complete = PowerShellComplete(Command("x"), {}, "mycli", "_X")

    assert complete.get_completion_args() == (["--name"], 'O"Brien File')


def test_powershell_source_quotes_program_name():
    prog_name = r"C:\Program Files\My 'app'.exe"
    quoted = "'C:\\Program Files\\My ''app''.exe'"

    complete = PowerShellComplete(Command("x"), {}, prog_name, "_X")
    source = complete.source()

    assert f"-CommandName {quoted}" in source
    assert f"& {quoted} 2>$null" in source
