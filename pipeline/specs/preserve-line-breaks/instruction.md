# Feature: Preserve Line Breaks While Wrapping Help Text

Modify the Click 8.5.1 source code in `/workspace/click`.

Click currently collapses line breaks within ordinary help-text paragraphs when
wrapping text. Add an opt-in mechanism that preserves intentional source line
breaks while still wrapping each individual line to the available width.

## Requirements

1. Extend `click.formatting.wrap_text` with a `preserve_line_breaks` parameter
   that defaults to `False`.
2. When enabled together with paragraph preservation, retain source line
   boundaries within paragraphs.
3. Wrap each source line independently instead of combining adjacent lines
   into a single paragraph.
4. Preserve the existing indentation behavior: the first source line uses
   the initial indentation, and subsequent source lines use the subsequent
   indentation.
5. Add a `preserve_line_breaks` class attribute to `HelpFormatter`, defaulting
   to `False`.
6. Make `HelpFormatter.write_text` and `HelpFormatter.write_dl` respect that
   class attribute when wrapping help text.
7. Allow applications to enable the behavior by subclassing `HelpFormatter`
   and setting `preserve_line_breaks = True`.
8. Preserve the existing `\b` raw-text behavior: raw blocks must remain
   unwrapped even when line preservation is enabled.
9. Keep the default behavior unchanged when the feature is not enabled.
10. Preserve blank-line paragraph separation and existing formatter behavior.

## Compatibility

- Do not enable line preservation by default.
- Do not change the existing meaning of `\b`.
- Preserve the existing `HelpFormatter` extension mechanism.
- Avoid unrelated changes to Click's formatting implementation.
- The implementation must pass the existing Click regression suite.
