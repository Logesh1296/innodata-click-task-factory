# Feature: Show Automatic Environment Variables in Option Error Hints

Modify the Click 8.5.1 source code in `/workspace/click`.

When an option is configured with `show_envvar=True`, its environment-variable
name must appear in relevant parameter error messages.

## Requirements

1. If an option has an explicit `envvar`, include that variable name in its
   error hint.
2. If no explicit `envvar` is configured, derive the variable name from
   `Context.auto_envvar_prefix` and the option name, following the same naming
   convention used by Click's help output.
3. Include the derived name in errors for missing required options and invalid
   option values.
4. Do not require the environment variable to exist in the process environment
   to display its name.
5. Respect `allow_from_autoenv`. Do not derive an automatic variable name when
   automatic environment variables are disabled for the option.
6. An explicitly configured `envvar` takes precedence for the displayed hint.
7. Preserve support for multiple explicitly configured environment-variable
   names and their existing formatting.
8. Do not display environment-variable names when `show_envvar=False`.
9. Preserve existing help output and all other Click behavior.

## Compatibility

- Keep the existing public API unchanged.
- Preserve explicit environment-variable behavior.
- Preserve automatic prefix inheritance for nested commands.
- Do not read environment-variable values merely to construct an error hint.
- Modify the existing Click implementation rather than introducing a separate
  command or error-handling framework.
- The implementation must pass the existing Click regression suite.
