import click
import pytest
from click.testing import CliRunner


@pytest.fixture
def runner():
    return CliRunner()


@pytest.mark.parametrize("use_secho", [False, True])
@pytest.mark.parametrize(
    ("variable", "value", "isatty", "expected"),
    [
        ("NO_COLOR", "1", True, "foo\n"),
        ("FORCE_COLOR", "1", False, "\x1b[31mfoo\x1b[0m\n"),
    ],
)
def test_environment_color_preference(
    monkeypatch, capfd, use_secho, variable, value, isatty, expected
):
    monkeypatch.delenv("NO_COLOR", raising=False)
    monkeypatch.delenv("FORCE_COLOR", raising=False)
    monkeypatch.setenv(variable, value)
    monkeypatch.setattr(click._compat, "isatty", lambda stream: isatty)

    if use_secho:
        click.secho("foo", fg="red")
    else:
        click.echo(click.style("foo", fg="red"))

    out, err = capfd.readouterr()
    assert out == expected
    assert err == ""


@pytest.mark.parametrize("use_secho", [False, True])
def test_no_color_takes_precedence_over_force_color(
    monkeypatch, capfd, use_secho
):
    monkeypatch.setenv("NO_COLOR", "1")
    monkeypatch.setenv("FORCE_COLOR", "1")
    monkeypatch.setattr(click._compat, "isatty", lambda stream: True)

    if use_secho:
        click.secho("foo", fg="red")
    else:
        click.echo(click.style("foo", fg="red"))

    out, err = capfd.readouterr()
    assert out == "foo\n"
    assert err == ""


@pytest.mark.parametrize(
    ("color", "variable", "value", "isatty", "expected"),
    [
        (True, "NO_COLOR", "1", False, "\x1b[31mfoo\x1b[0m\n"),
        (False, "FORCE_COLOR", "1", True, "foo\n"),
    ],
)
def test_explicit_echo_color_overrides_environment(
    monkeypatch, capfd, color, variable, value, isatty, expected
):
    monkeypatch.delenv("NO_COLOR", raising=False)
    monkeypatch.delenv("FORCE_COLOR", raising=False)
    monkeypatch.setenv(variable, value)
    monkeypatch.setattr(click._compat, "isatty", lambda stream: isatty)

    click.echo(click.style("foo", fg="red"), color=color)

    out, err = capfd.readouterr()
    assert out == expected
    assert err == ""


@pytest.mark.parametrize(
    ("context_color", "variable", "value", "isatty", "expected"),
    [
        (True, "NO_COLOR", "1", False, "\x1b[31mfoo\x1b[0m\n"),
        (False, "FORCE_COLOR", "1", True, "foo\n"),
    ],
)
def test_context_color_overrides_environment(
    monkeypatch, capfd, context_color, variable, value, isatty, expected
):
    monkeypatch.delenv("NO_COLOR", raising=False)
    monkeypatch.delenv("FORCE_COLOR", raising=False)
    monkeypatch.setenv(variable, value)
    monkeypatch.setattr(click._compat, "isatty", lambda stream: isatty)

    ctx = click.Context(click.Command("test"), color=context_color)

    with ctx:
        click.echo(click.style("foo", fg="red"))

    out, err = capfd.readouterr()
    assert out == expected
    assert err == ""


@pytest.mark.parametrize(
    ("isatty", "expected"),
    [
        (True, "\x1b[31mfoo\x1b[0m\n"),
        (False, "foo\n"),
    ],
)
def test_empty_environment_values_preserve_tty_detection(
    monkeypatch, capfd, isatty, expected
):
    monkeypatch.setenv("NO_COLOR", "")
    monkeypatch.setenv("FORCE_COLOR", "")
    monkeypatch.setattr(click._compat, "isatty", lambda stream: isatty)

    click.echo(click.style("foo", fg="red"))

    out, err = capfd.readouterr()
    assert out == expected
    assert err == ""
