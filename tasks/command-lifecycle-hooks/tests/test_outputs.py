import click
import pytest
from click.testing import CliRunner


def invoke(command, *args):
    return CliRunner().invoke(command, list(args), standalone_mode=False)


def test_before_and_after_hooks_preserve_result():
    events = []

    @click.command()
    def cli():
        events.append("command")
        return "original-result"

    @cli.before_invoke
    def before(ctx):
        events.append(("before", ctx.command.name))

    @cli.after_invoke
    def after(ctx, result):
        events.append(("after", result))
        return "ignored-result"

    result = invoke(cli)

    assert result.exception is None
    assert result.return_value == "original-result"
    assert events == [
        ("before", "cli"),
        "command",
        ("after", "original-result"),
    ]


def test_multiple_hooks_preserve_registration_order():
    events = []

    @click.command()
    def cli():
        events.append("command")

    @cli.before_invoke
    def before_one(ctx):
        events.append("before_one")

    @cli.before_invoke
    def before_two(ctx):
        events.append("before_two")

    @cli.after_invoke
    def after_one(ctx, result):
        events.append("after_one")

    @cli.after_invoke
    def after_two(ctx, result):
        events.append("after_two")

    result = invoke(cli)

    assert result.exception is None
    assert events == [
        "before_one",
        "before_two",
        "command",
        "after_one",
        "after_two",
    ]


def test_before_hook_exception_prevents_command():
    events = []

    class HookFailure(Exception):
        pass

    @click.command()
    def cli():
        events.append("command")

    @cli.before_invoke
    def before(ctx):
        events.append("before")
        raise HookFailure("before failed")

    result = invoke(cli)

    assert isinstance(result.exception, HookFailure)
    assert str(result.exception) == "before failed"
    assert events == ["before"]


def test_command_exception_skips_after_hooks():
    events = []

    class CommandFailure(Exception):
        pass

    @click.command()
    def cli():
        events.append("command")
        raise CommandFailure("command failed")

    @cli.before_invoke
    def before(ctx):
        events.append("before")

    @cli.after_invoke
    def after(ctx, result):
        events.append("after")

    result = invoke(cli)

    assert isinstance(result.exception, CommandFailure)
    assert str(result.exception) == "command failed"
    assert events == ["before", "command"]


def test_after_hook_exception_propagates():
    events = []

    class AfterFailure(Exception):
        pass

    @click.command()
    def cli():
        events.append("command")
        return "result"

    @cli.after_invoke
    def after(ctx, result):
        events.append(("after", result))
        raise AfterFailure("after failed")

    result = invoke(cli)

    assert isinstance(result.exception, AfterFailure)
    assert str(result.exception) == "after failed"
    assert events == ["command", ("after", "result")]


def test_context_invoke_runs_command_hooks():
    events = []

    @click.command()
    def child():
        events.append("child")
        return "child-result"

    @child.before_invoke
    def before(ctx):
        events.append("before")

    @child.after_invoke
    def after(ctx, result):
        events.append(("after", result))

    @click.command()
    @click.pass_context
    def cli(ctx):
        return ctx.invoke(child)

    result = invoke(cli)

    assert result.exception is None
    assert result.return_value == "child-result"
    assert events == [
        "before",
        "child",
        ("after", "child-result"),
    ]


def test_context_invoke_plain_callback_does_not_run_command_hooks():
    events = []

    def child_callback():
        events.append("callback")
        return "callback-result"

    child = click.Command("child", callback=child_callback)

    @child.before_invoke
    def before(ctx):
        events.append("before")

    @child.after_invoke
    def after(ctx, result):
        events.append("after")

    @click.command()
    @click.pass_context
    def cli(ctx):
        return ctx.invoke(child.callback)

    result = invoke(cli)

    assert result.exception is None
    assert result.return_value == "callback-result"
    assert events == ["callback"]


def test_group_subcommand_runs_lifecycle_hooks():
    events = []

    @click.group()
    def cli():
        events.append("group")

    @cli.command()
    def child():
        events.append("child")
        return "child-result"

    @child.before_invoke
    def before(ctx):
        events.append("before")

    @child.after_invoke
    def after(ctx, result):
        events.append(("after", result))

    result = invoke(cli, "child")

    assert result.exception is None
    assert result.return_value == "child-result"
    assert events == [
        "group",
        "before",
        "child",
        ("after", "child-result"),
    ]


def test_chained_commands_run_lifecycle_hooks():
    events = []

    @click.group(chain=True)
    def cli():
        events.append("group")

    @cli.command()
    def first():
        events.append("first")
        return "first-result"

    @cli.command()
    def second():
        events.append("second")
        return "second-result"

    @first.before_invoke
    def before_first(ctx):
        events.append("before_first")

    @first.after_invoke
    def after_first(ctx, result):
        events.append(("after_first", result))

    @second.before_invoke
    def before_second(ctx):
        events.append("before_second")

    @second.after_invoke
    def after_second(ctx, result):
        events.append(("after_second", result))

    result = invoke(cli, "first", "second")

    assert result.exception is None
    assert result.return_value == ["first-result", "second-result"]
    assert events == [
        "group",
        "before_first",
        "first",
        ("after_first", "first-result"),
        "before_second",
        "second",
        ("after_second", "second-result"),
    ]


def test_hook_registrations_are_command_instance_local():
    events = []

    @click.command()
    def first():
        events.append("first")

    @click.command()
    def second():
        events.append("second")

    @first.before_invoke
    def before(ctx):
        events.append("first_hook")

    first_result = invoke(first)
    second_result = invoke(second)

    assert first_result.exception is None
    assert second_result.exception is None
    assert events == ["first_hook", "first", "second"]


def test_group_result_callback_remains_unchanged():
    events = []

    @click.group()
    def cli():
        pass

    @cli.command()
    def child():
        events.append("child")
        return "child-result"

    @child.before_invoke
    def before(ctx):
        events.append("before")

    @child.after_invoke
    def after(ctx, result):
        events.append(("after", result))

    @cli.result_callback()
    def process_result(result):
        events.append(("result_callback", result))
        return f"processed:{result}"

    result = invoke(cli, "child")

    assert result.exception is None
    assert result.return_value == "processed:child-result"
    assert events == [
        "before",
        "child",
        ("after", "child-result"),
        ("result_callback", "child-result"),
    ]
