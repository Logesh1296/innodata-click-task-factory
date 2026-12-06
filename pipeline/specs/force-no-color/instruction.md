# Feature: Support FORCE_COLOR and NO_COLOR Environment Variables

Modify the Click 8.5.1 source code in `/workspace/click`.

Click must respect the `FORCE_COLOR` and `NO_COLOR` environment variables
when determining whether ANSI color codes should be preserved in output.

## Requirements

1. A non-empty `NO_COLOR` environment variable must disable color.
2. A non-empty `FORCE_COLOR` environment variable must enable color.
3. `NO_COLOR` must take precedence when both variables are non-empty.
4. Empty values for either variable must be treated as unset.
5. Explicit `color=True` or `color=False` arguments must take precedence
   over environment variables.
6. An explicitly configured `Context.color` value must take precedence
   over environment variables.
7. When neither environment variable provides a preference, preserve
   the existing terminal-based color detection behavior.
8. Apply the behavior to both `click.echo()` and `click.secho()`.
9. Preserve existing behavior when color is explicitly configured.
10. Keep the existing public API unchanged.

## Compatibility

- Modify the existing Click implementation.
- Do not introduce a separate output or color-handling framework.
- Preserve existing ANSI stripping behavior when color is disabled.
- Preserve existing behavior for byte output.
- The implementation must pass the existing Click regression suite.
