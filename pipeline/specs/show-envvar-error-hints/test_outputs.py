import click
import pytest
from click.testing import CliRunner


@pytest.fixture
def runner():
    return CliRunner()


def test_missing_required_option_shows_auto_envvar(runner):
    @click.command()
    @click.option("--port", type=int, required=True, show_envvar=True)
    def cmd(port):
        pass

    result = runner.invoke(cmd, [], auto_envvar_prefix="MYAPP")

    assert result.exit_code == 2
    assert "Missing option '--port' (env var: 'MYAPP_PORT')." in result.output


def test_invalid_option_value_shows_auto_envvar(runner):
    @click.command()
    @click.option("--port", type=int, show_envvar=True)
    def cmd(port):
        pass

    result = runner.invoke(
        cmd, ["--port", "invalid"], auto_envvar_prefix="MYAPP"
    )

    assert result.exit_code == 2
    assert "Invalid value for '--port' (env var: 'MYAPP_PORT')" in result.output


def test_nested_command_shows_inherited_auto_envvar(runner):
    @click.group()
    def cli():
        pass

    @cli.command("serve-api")
    @click.option("--port", type=int, required=True, show_envvar=True)
    def serve_api(port):
        pass

    result = runner.invoke(
        cli, ["serve-api"], auto_envvar_prefix="MYAPP"
    )

    assert result.exit_code == 2
    assert "MYAPP_SERVE_API_PORT" in result.output


def test_explicit_envvar_takes_precedence_over_auto_prefix(runner):
    @click.command()
    @click.option(
        "--port",
        type=int,
        envvar="CUSTOM_PORT",
        required=True,
        show_envvar=True,
    )
    def cmd(port):
        pass

    result = runner.invoke(cmd, [], auto_envvar_prefix="MYAPP")

    assert result.exit_code == 2
    assert "(env var: 'CUSTOM_PORT')" in result.output
    assert "MYAPP_PORT" not in result.output


def test_allow_from_autoenv_false_disables_automatic_hint(runner):
    @click.command()
    @click.option(
        "--port",
        type=int,
        required=True,
        show_envvar=True,
        allow_from_autoenv=False,
    )
    def cmd(port):
        pass

    result = runner.invoke(cmd, [], auto_envvar_prefix="MYAPP")

    assert result.exit_code == 2
    assert "Missing option '--port'." in result.output
    assert "MYAPP_PORT" not in result.output


def test_show_envvar_false_does_not_show_automatic_hint(runner):
    @click.command()
    @click.option("--port", type=int, required=True)
    def cmd(port):
        pass

    result = runner.invoke(cmd, [], auto_envvar_prefix="MYAPP")

    assert result.exit_code == 2
    assert "Missing option '--port'." in result.output
    assert "MYAPP_PORT" not in result.output


def test_explicit_multiple_envvars_keep_existing_format(runner):
    @click.command()
    @click.option(
        "--port",
        type=int,
        envvar=["PRIMARY_PORT", "FALLBACK_PORT"],
        required=True,
        show_envvar=True,
    )
    def cmd(port):
        pass

    result = runner.invoke(cmd, [])

    assert result.exit_code == 2
    assert "(env var: 'PRIMARY_PORT', 'FALLBACK_PORT')" in result.output
