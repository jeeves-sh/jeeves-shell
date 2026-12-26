from pathlib import Path
from typing import Annotated

import sh
import typer

PACKAGE = 'jeeves_shell'

MYPY_FLAGS = (
    '--disallow-redefinition',
    '--check-untyped-defs',
    '--disallow-any-explicit',
    '--disallow-any-generics',
    '--disallow-untyped-calls',
    '--ignore-missing-imports',
    '--implicit-reexport',
    '--local-partial-types',
    '--strict-optional',
    '--strict-equality',
    '--no-implicit-optional',
    '--warn-no-return',
    '--warn-unused-ignores',
    '--warn-redundant-casts',
    '--warn-unused-configs',
    '--warn-unreachable',
)

FLAKE8_FLAGS = (
    '--format=wemake',
    '--show-source',
    '--select=WPS',
    '--ignore=DAR,WPS354,WPS332,WPS237',
)

PYTEST_FLAGS = (
    '--strict-markers',
    '--strict-config',
    '--tb=short',
    '--doctest-modules',
)

COVERAGE_FLAGS = (
    f'--cov={PACKAGE}',
    '--cov-report=term:skip-covered',
    '--cov-report=html',
    '--cov-report=xml',
    '--cov-branch',
    '--cov-fail-under=100',
)


def _changed_python_files() -> list[str]:
    """Python files that differ from origin/master and still exist."""
    return sh.git.diff(
        'origin/master',
        '--name-only',
        '--diff-filter=d',
        '--',
        '*.py',
        _tty_out=False,
    ).split()


def lint():
    """Lint changed files, check types, dependencies and the lock file."""
    if changed_files := _changed_python_files():
        sh.ruff.check(*changed_files, _fg=True)
        sh.flake8(*FLAKE8_FLAGS, *changed_files, _fg=True)

    sh.mypy(PACKAGE, *MYPY_FLAGS, _fg=True)
    sh.uv.lock('--check', _fg=True)
    sh.uv.pip.check(_fg=True)


def test(
    paths: Annotated[list[Path] | None, typer.Argument()] = None,
):
    """Run unit tests; measure coverage unless paths are given."""
    if paths:
        sh.pytest(*PYTEST_FLAGS, '-vv', *paths, _fg=True)
    else:
        sh.pytest(*PYTEST_FLAGS, *COVERAGE_FLAGS, 'tests', _fg=True)


def deploy_to_github_pages():
    """Build the docs & deploy → gh-pages branch."""
    sh.mkdocs('gh-deploy', '--force', '--clean', '--verbose')


def serve():
    """Serve documentation locally."""
    sh.mkdocs.serve('-a', 'localhost:8971', _fg=True)


def cover_image():
    """Generate cover image for the front page."""
    assets = Path(__file__).parent / 'docs/assets'
    sh.convert(
        assets / 'cover-original.png',
        '-crop',
        'x400+0+100',
        assets / 'cover.png',
    )
