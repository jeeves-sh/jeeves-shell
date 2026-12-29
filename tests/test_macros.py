from pathlib import Path

import pytest

import macros

EXAMPLE = '''
def hi(name: str):
    print(f'Hello {name}!')

def crash():
    raise ValueError('boom')

def quiet():
    raise SystemExit(2)
'''


@pytest.fixture
def docs_dir(tmp_path: Path) -> Path:
    (tmp_path / 'example.py').write_text(EXAMPLE)
    return tmp_path


def _run(
    docs_dir: Path,
    *args: str,
    expected_error: str | None = None,
) -> str:
    return macros.j(
        'example.py',
        docs_dir=docs_dir,
        args=list(args),
        environment={'JEEVES_DISABLE_PLUGINS': 'true'},
        expected_error=expected_error,
    )


def test_success_and_help(docs_dir: Path) -> None:
    assert 'Hello John!' in _run(docs_dir, 'hi', 'John')
    assert 'Usage: ' in _run(docs_dir)


@pytest.mark.parametrize('command', ['crash', 'quiet', 'unknown'])
def test_unexpected_error(command: str, docs_dir: Path) -> None:
    with pytest.raises(ValueError, match='exited with'):
        _run(docs_dir, command)


def test_expected_error(docs_dir: Path) -> None:
    page = _run(docs_dir, 'unknown', expected_error='No such command')
    assert 'danger' in page


def test_different_error(docs_dir: Path) -> None:
    with pytest.raises(ValueError, match='exited with'):
        _run(docs_dir, 'unknown', expected_error='Invalid value')


def test_missing_error(docs_dir: Path) -> None:
    with pytest.raises(ValueError, match='exited with 0'):
        _run(docs_dir, 'hi', 'John', expected_error='Invalid value')
