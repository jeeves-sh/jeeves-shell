# AGENTS.md

This repository follows these **commit guidelines**:

- **One line commit messages**: subject line only (no body), concise and imperative.
- **One file per commit**: each commit should modify exactly one file (add/modify/rename).

When making changes:

- Prefer multiple small commits over one large commit.
- Keep commits ordered so history stays bisectable (e.g. config/tooling changes before regenerated lockfiles).
- Manage dependencies with `uv`; `uv sync` creates `.venv`.
- Run `uv run j lint` and `uv run j test` before opening a pull request.
- After changing `README.md` or `docs/`, run `uv run j lint-documentation` (requires [Vale](https://vale.sh)) and fix the errors. Add correct words that Vale does not know to `styles/config/vocabularies/Jeeves/accept.txt`.
