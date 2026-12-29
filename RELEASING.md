# Release `jeeves-shell` to PyPI

You need a [PyPI API token](https://pypi.org/manage/account/token/) with the scope of the project `jeeves-shell`.

1. On a new branch, choose the new version: `minor`, or `major` if existing `jeeves.py` files or plugins must change.

    ```shell
    uv version --bump minor
    ```

2. Merge the changes to `pyproject.toml` & `uv.lock` into `master` through a pull request.

3. Get the merged version, and make sure that `git status` shows no changes:

    ```shell
    git switch master
    git pull --ff-only
    git status --short
    ```

4. Build the packages:

    ```shell
    uv build --clear
    ```

5. Try the package. This must list the commands of this project, such as `lint`:

    ```shell
    uvx --isolated --with sh --from dist/*.whl j --help
    ```

6. Publish. Enter `__token__` as the username, and the token as the password:

    ```shell
    uv publish
    ```

    PyPI never accepts the same version twice, even if you delete it.

7. Check [the project page](https://pypi.org/project/jeeves-shell/), then install the new version from PyPI:

    ```shell
    uvx --refresh --with sh --from jeeves-shell@latest j --help
    ```
