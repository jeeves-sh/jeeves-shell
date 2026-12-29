"""MkDocs macros for the documentation site."""
import functools
import os
import shutil
import tempfile
import textwrap
from pathlib import Path

from mkdocs_macros.plugin import MacrosPlugin
from sh import j as jeeves
from sh import python

USAGE_ERROR = 2
MAXIMUM_EXIT_CODE = 255

STDERR_TEMPLATE = """
!!! danger "Error"
    ```
{stderr}
    ```
"""


PYTHON_TEMPLATE = """
```python title="{path}"
{code}
```

{annotations}

⇒
```python title="{cmd} {path}"
{stdout}
```

{stderr}
"""


JEEVES_TEMPLATE = """
``` title="↦ {cmd}"
{stdout}
```

{stderr}
"""


CODE_TEMPLATE = """
```{language} title="{title}"
{code}
```

{annotations}
"""


def format_annotations(annotations: list[str]) -> str:
    """Format annotations for mkdocs-material to accept them."""
    enumerated_annotations = enumerate(annotations, start=1)

    return '\n\n'.join(
        f'{number}. {annotation}'
        for number, annotation in enumerated_annotations
    )



def code(  # noqa: WPS211
    path: str,
    docs_dir: Path,
    language: str | None = None,
    title: str | None = None,
    annotations: list[str] | None = None,
    indent: int | None = None,
) -> str:
    code_content = (docs_dir / path).read_text()

    response = CODE_TEMPLATE.format(
        language=language,
        code=code_content,
        title=title or path,
        annotations=format_annotations(annotations or []),
    )

    if indent:
        return textwrap.indent(
            response,
            ' ' * indent,
        )

    return response


def run_python_script(  # noqa: WPS210
    path: str,
    docs_dir: Path,
    annotations: list[str] | None = None,
    args: list[str] | None = None,
) -> str:
    if annotations is None:
        annotations = []

    if args is None:
        args = []

    code_path = docs_dir / path
    code = code_path.read_text()

    _, stdout, stderr = python.run(*args, code_path, retcode=None)

    cmd = 'python'
    if args:
        formatted_args = ' '.join(args)
        cmd = f'{cmd} {formatted_args}'

    return PYTHON_TEMPLATE.format(
        path=path,
        code=code,
        stdout=stdout,
        stderr=stderr,
        annotations=format_annotations(annotations),
        cmd=cmd,
    )


def formatted_stderr(stderr: str | None) -> str:
    if not stderr:
        return ''

    return STDERR_TEMPLATE.format(stderr=textwrap.indent(stderr, prefix='    '))


def _run_jeeves(
    args: list[str],
    directory: Path,
    environment: dict[str, str],
    expected_error: str | None,
) -> tuple[str, str]:
    """Return stdout and stderr. Raise an exception on an unexpected result."""
    process = jeeves(
        *args,
        _cwd=str(directory),
        _env=environment,
        _tty_out=False,
        _ok_code=list(range(MAXIMUM_EXIT_CODE + 1)),
        _return_cmd=True,
    )
    stdout, stderr = process.stdout.decode(), process.stderr.decode()

    if expected_error:
        is_expected = process.exit_code and expected_error in stderr
        stdout = stdout or '(stdout is empty)'
    elif process.exit_code == USAGE_ERROR:
        # Typer exits with this code after it shows help for a missing command.
        is_expected = 'Usage: ' in stdout and not stderr
    else:
        is_expected = not process.exit_code

    if not is_expected:
        raise ValueError(
            f'`j` with arguments {args} exited with {process.exit_code}.\n'
            + f'Expected error: {expected_error}\n{stdout}\n{stderr}',
        )

    return stdout, stderr if expected_error else ''


def j(  # noqa: WPS111, WPS210, WPS211
    path: str | None,
    docs_dir: Path,
    annotations: list[str] | None = None,
    args: list[str] | None = None,
    environment: dict[str, str] | None = None,
    expected_error: str | None = None,
) -> str:
    """
    Run `j` on an example. Fail the build on an unexpected result.

    If the example must fail, `expected_error` is a part of its error message.
    """
    environment = environment or {}

    environment = {
        **os.environ,
        **environment,
        'TERM': 'dumb',
    }

    if annotations is None:
        annotations = []

    if args is None:
        args = []

    with tempfile.TemporaryDirectory() as raw_directory:
        directory = Path(raw_directory)

        if path is not None:
            code_path = docs_dir / path

            if code_path.is_file():
                (directory / 'jeeves.py').write_text(code_path.read_text())

            else:
                shutil.copytree(
                    code_path,
                    directory / 'jeeves',
                )

        stdout, stderr = _run_jeeves(
            args,
            directory=directory,
            environment=environment,
            expected_error=expected_error,
        )

    cmd = 'j'
    if args:
        formatted_args = ' '.join(args)
        cmd = f'{cmd} {formatted_args}'

    return JEEVES_TEMPLATE.format(
        path=path,
        code=code,
        stdout=stdout,
        stderr=formatted_stderr(stderr),
        annotations=format_annotations(annotations),
        cmd=cmd,
    )


def define_env(env: MacrosPlugin) -> None:
    """Hook function."""
    env.macro(
        functools.partial(
            run_python_script,
            docs_dir=Path(env.conf['docs_dir']),
        ),
        name='run_python_script',
    )

    env.macro(
        functools.partial(
            j,
            docs_dir=Path(env.conf['docs_dir']),
        ),
        name='j',
    )

    env.macro(
        functools.partial(
            code,
            docs_dir=Path(env.conf['docs_dir']),
        ),
        name='code',
    )
