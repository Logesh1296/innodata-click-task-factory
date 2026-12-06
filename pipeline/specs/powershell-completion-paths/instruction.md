# Feature: Fix PowerShell Shell Completion Argument Parsing

Modify the Click 8.5.1 source code in `/workspace/click`.

PowerShell completion currently uses POSIX-style argument splitting.
This causes Windows paths to lose backslashes and mishandles PowerShell
quoting rules. The generated completion script also fails when the
executable path contains spaces or apostrophes.

## Requirements

1. Implement PowerShell-specific argument parsing. Do not change the
   existing POSIX argument splitter used by Bash and Zsh.
2. Preserve backslashes as literal characters in PowerShell arguments.
3. Support PowerShell single-quoted strings, including doubled single
   quotes used to represent an apostrophe.
4. Support backtick escaping outside single-quoted strings and within
   double-quoted strings.
5. Preserve spaces inside quoted arguments and escaped whitespace.
6. Handle incomplete trailing tokens without raising an exception.
7. Quote the executable name in the generated PowerShell completion
   script so paths containing spaces work correctly.
8. Escape embedded apostrophes in the executable name using PowerShell's
   single-quoted string convention (doubling the apostrophe).
9. Apply the correctly quoted executable name both to
   `Register-ArgumentCompleter -CommandName` and to the executable
   invocation in the script.
10. Preserve existing completion behavior for other supported shells.

## Compatibility

- Keep the existing public Click APIs unchanged.
- Do not modify Bash, Zsh, or Fish argument parsing.
- Keep the existing PowerShell completion output format.
- Modify the existing Click implementation rather than introducing
  a separate completion framework.
- Pass the existing Click regression suite.
