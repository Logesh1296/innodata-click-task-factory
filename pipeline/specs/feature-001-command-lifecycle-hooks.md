# Feature 001: Native Command Lifecycle Hooks

## Objective
Introduce native before-invocation and after-invocation hooks
for Click commands without requiring Command subclassing.

## Public API

Each Command instance exposes:

    command.before_invoke
    command.after_invoke

Both methods act as decorators.

Example:

    @cli.before_invoke
    def start(ctx):
        ...

    @cli.after_invoke
    def finish(ctx, result):
        ...

Multiple callbacks can be registered on either hook.

## Required Behavior

1. Before hooks execute in registration order.
2. Before hooks execute immediately before the command callback.
3. After hooks execute in registration order after successful execution.
4. After hooks receive the invocation Context and command result.
5. After-hook return values do not replace the command result.
6. A before-hook exception prevents command execution.
7. A command exception skips all after hooks.
8. Original command exceptions propagate unchanged.
9. An exception raised by an after hook propagates to the caller.
10. Hooks execute once per command invocation.
11. Hooks work with normal CLI invocation.
12. Hooks also work with Context.invoke(command).
13. Invoking a plain Python callback through Context.invoke() does
    not trigger command lifecycle hooks.
14. Hooks registered on one Command do not affect other commands.
15. Group and chained command execution preserve hook behavior.

## Compatibility

- Preserve existing Command constructor behavior.
- Preserve custom Command subclass compatibility.
- Preserve existing exception propagation.
- Preserve Group.result_callback() behavior.
- Do not alter argument parsing or help formatting.

## Testing Requirements

- Test multiple before and after hooks.
- Test registration order.
- Test successful command execution.
- Test before-hook exceptions.
- Test command callback exceptions.
- Test after-hook exceptions.
- Test Context.invoke() integration.
- Test Group and chained command execution.
- Run the complete existing Click regression suite.

## Benchmark Requirements

Feature tests must fail against the unmodified baseline
and pass after implementation.
