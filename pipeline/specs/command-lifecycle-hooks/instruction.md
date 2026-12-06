# Feature: Native Command Lifecycle Hooks

Modify the Click 8.5.1 source code in `/workspace/click`.

Implement two decorator-based registration methods on every `click.Command` instance:

    @command.before_invoke
    def before(ctx):
        ...

    @command.after_invoke
    def after(ctx, result):
        ...

## Requirements

1. Support multiple before-invocation callbacks per command.
2. Support multiple after-invocation callbacks per command.
3. Execute before callbacks in registration order, immediately before command execution.
4. Execute after callbacks in registration order, after successful command execution.
5. Pass the invocation's `click.Context` to before callbacks.
6. Pass the invocation's context and command result to after callbacks.
7. Lifecycle callback return values must not replace the command result.
8. A before callback exception must prevent command execution and propagate unchanged.
9. A command exception must skip all after callbacks and propagate unchanged.
10. An after callback exception must propagate to the caller.
11. Hooks must work through normal CLI invocation and `Context.invoke(command)`.
12. Hooks must work with group subcommands and chained commands.
13. Invoking an ordinary Python callback through `Context.invoke()` must not trigger command lifecycle hooks.
14. Callback registrations must remain isolated between Command instances.

## Compatibility

- Preserve existing Click APIs and behavior.
- Preserve command parsing and resolution.
- Preserve `Group.result_callback()` behavior.
- Maintain compatibility with supported Python versions.
- Modify the existing Click source rather than implementing a separate CLI framework.

The implementation must pass the existing Click regression suite.
