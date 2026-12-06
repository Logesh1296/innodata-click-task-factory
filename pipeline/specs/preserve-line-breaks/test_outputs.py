import click


def test_wrap_text_preserves_line_breaks_and_wraps_each_line():
    text = (
        "First line contains several words\n"
        "Second line has several words"
    )

    result = click.formatting.wrap_text(
        text,
        width=18,
        preserve_paragraphs=True,
        preserve_line_breaks=True,
    )

    assert result == (
        "First line\n"
        "contains several\n"
        "words\n"
        "Second line has\n"
        "several words"
    )


def test_wrap_text_default_behavior_still_collapses_line_breaks():
    text = (
        "First line contains several words\n"
        "Second line has several words"
    )

    result = click.formatting.wrap_text(
        text,
        width=18,
        preserve_paragraphs=True,
    )

    assert "words Second line" in result
    assert "words\nSecond line" not in result


def test_wrap_text_preserves_raw_blocks_without_wrapping():
    raw_lines = (
        "This raw line is deliberately much longer than the configured width\n"
        "This second raw line must also remain intact"
    )
    text = (
        "This ordinary line contains several words\n"
        "\n"
        "\b\n"
        f"{raw_lines}\n"
        "\n"
        "This final ordinary line contains several words"
    )

    result = click.formatting.wrap_text(
        text,
        width=18,
        preserve_paragraphs=True,
        preserve_line_breaks=True,
    )

    assert raw_lines in result


def test_custom_formatter_preserves_command_help_line_breaks():
    class PreserveLineBreaksFormatter(click.HelpFormatter):
        preserve_line_breaks = True

    class CustomContext(click.Context):
        formatter_class = PreserveLineBreaksFormatter

    class CustomCommand(click.Command):
        context_class = CustomContext

    command = CustomCommand(
        "test",
        help=(
            "First line contains several words\n"
            "Second line has several words"
        ),
    )
    context = command.make_context("test", [], terminal_width=18)
    formatter = context.make_formatter()

    command.format_help_text(context, formatter)

    assert formatter.getvalue() == (
        "  First line\n"
        "  contains several\n"
        "  words\n"
        "  Second line has\n"
        "  several words\n"
    )


def test_custom_formatter_preserves_option_help_line_breaks():
    class PreserveLineBreaksFormatter(click.HelpFormatter):
        preserve_line_breaks = True

    class CustomContext(click.Context):
        formatter_class = PreserveLineBreaksFormatter

    class CustomCommand(click.Command):
        context_class = CustomContext

    command = CustomCommand(
        "test",
        params=[
            click.Option(
                ["--value"],
                help=(
                    "First source line.\n"
                    "Second source line contains many words"
                ),
            )
        ],
    )

    context = command.make_context("test", [], terminal_width=45)
    output = context.get_help()

    assert (
        "  --value TEXT  First source line.\n"
        "                Second source line contains\n"
        "                many words\n"
    ) in output
