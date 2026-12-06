Fix callable default resolution in the Click 8.5.1 checkout at `/workspace/click`.

When Click parses with `resilient_parsing=True`, skip callable defaults on parameters and in the context's `default_map`. Treat a skipped default as missing, including when a map entry overrides a parameter default. Shell completion must still produce the expected candidates without evaluating unrelated defaults.

Keep static defaults and normal parsing behavior, including the precedence of explicit input, environment variables, and mapped defaults. Preserve the existing public API and keep the Click test suite passing.
