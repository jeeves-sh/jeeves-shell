from pathlib import Path
from typing import Annotated

import sh
import typer

PACKAGE = 'jeeves_shell'

LINTED_PATHS = (PACKAGE, 'jeeves.py', 'macros.py', 'tests')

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


def lint():
    """Lint project code, check types, dependencies and the lock file."""
    sh.ruff.check(*LINTED_PATHS, _fg=True)
    sh.flake8(*LINTED_PATHS, _fg=True)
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
