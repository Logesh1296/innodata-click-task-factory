import click
import pytest
from click.shell_completion import BashComplete


@pytest.mark.parametrize("mapped", [False, True])
@pytest.mark.parametrize("resilient", [False, True])
@pytest.mark.parametrize("argument", [False, True])
def test_default_resolution(mapped, resilient, argument):
    calls = []

    def factory():
        calls.append(1)
        return "calculated"

    default = "fallback" if mapped else factory
    param = (
        click.Argument(["value"], default=default)
        if argument
        else click.Option(["--value"], default=default)
    )
    cli = click.Command("demo", params=[param, click.Option(["--port"], default=17)])
    mapping = {"value": factory, "port": 21} if mapped else {}
    with cli.make_context(
        "demo", [], resilient_parsing=resilient, default_map=mapping
    ) as ctx:
        assert calls == ([] if resilient else [1])
        assert ctx.params["value"] == (None if resilient else "calculated")
        assert ctx.params["port"] == (21 if mapped else 17)


def test_unrelated_default_during_shell_completion():
    calls = []
    cli = click.Command(
        "demo",
        params=[
            click.Option(["--profile"], default=lambda: calls.append(1)),
            click.Option(["--target"], type=click.Choice(["local", "remote"])),
        ],
    )
    shell = BashComplete(cli, {}, "demo", "_DEMO_COMPLETE")
    assert [item.value for item in shell.get_completions(["--target"], "lo")] == [
        "local"
    ]
    assert calls == []


@pytest.mark.parametrize("resilient", [False, True])
def test_explicit_and_environment_values(monkeypatch, resilient):
    calls = []
    param = click.Option(["--name"], envvar="DEMO_NAME")
    cli = click.Command("demo", params=[param])
    mapping = {"name": lambda: calls.append(1)}
    monkeypatch.setenv("DEMO_NAME", "environment")
    for args, expected in [([], "environment"), (["--name", "explicit"], "explicit")]:
        with cli.make_context(
            "demo", args, resilient_parsing=resilient, default_map=mapping
        ) as ctx:
            assert ctx.params["name"] == expected
    assert calls == []
