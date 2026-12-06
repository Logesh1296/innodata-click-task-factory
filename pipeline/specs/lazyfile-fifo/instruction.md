# Prevent eager opening of named pipes in LazyFile

Click's `click.utils._LazyFile` performs an early open-and-close check for
paths opened in read mode. This helps detect file errors during construction.

However, opening a named pipe (FIFO) during construction can interfere with
the process writing to it. A FIFO should remain unopened until the caller
actually accesses the lazy file.

Update `_LazyFile` so that:

1. Read-mode regular files retain the existing early open-and-close validation.
2. Named pipes are not opened during construction.
3. FIFO detection must not cause metadata lookup errors to bypass the existing
   early-open validation behavior.
4. The file must still be opened normally when the lazy file is actually used.
5. Write-mode behavior and handling of the special `"-"` filename must remain
   unchanged.

Add regression tests for the FIFO behavior. Keep the change focused and
preserve existing Click behavior for ordinary files.
