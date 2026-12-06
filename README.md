# Click Task Factory

Build a Harbor task from a feature specification and the pinned Pallets Click 8.5.1 commit. Each specification supplies a human-authored contract, acceptance tests, and reference patch. The factory generates the package, runs the tests on the original source, applies the patch in a temporary copy, and reruns the tests. Package generation and verification use zero model tokens.

## Reproduce a task

On Linux or WSL with Bash, Git, tar, Python 3.11+ and venv support, run this from a fresh clone:

```bash
./pipeline/build-task resilient-callable-defaults
```

The default command fetches upstream commit `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1` and installs Click and pytest in a temporary virtual environment. Five acceptance cases fail on the baseline and all eleven pass with the patch. The resulting `generated/resilient-callable-defaults/` contains pristine source and a separate solution. Supply a new directory as a second argument to repeat a build. With Harbor 0.25.0 on PATH, the build also runs Harbor lint. To run the container trial with Docker available:

```bash
harbor run --path generated/resilient-callable-defaults --agent oracle --n-concurrent 1
```

## Available specifications

| Slug | Behavior |
| --- | --- |
| command-lifecycle-hooks | Run hooks before and after a command callback |
| show-envvar-error-hints | Include automatic environment variable names in errors |
| powershell-completion-paths | Preserve Windows paths during completion |
| lazyfile-fifo | Defer opening named pipes |
| force-no-color | Honor color environment settings |
| preserve-line-breaks | Preserve explicit line breaks while wrapping help |
| resilient-callable-defaults | Avoid evaluating callable defaults during completion |

The **pipeline/specs/** directories are generator inputs. **pipeline/templates/** defines the shared Harbor environment, verifier and solution entry points. **tasks/** contains the seven previously packaged examples. Add a new spec directory using the same four files as an existing spec and run the builder with its slug. No prebuilt task directory is read by the builder.

For repeated local builds, set `CLICK_REPO` to an existing Click Git checkout containing the pinned commit and `PYTEST_PYTHON` to a Python interpreter with pytest and Click 8.5.1 installed. The local verification gate exercises the feature tests. Harbor's separate verifier runs the feature tests and the upstream suite together.
