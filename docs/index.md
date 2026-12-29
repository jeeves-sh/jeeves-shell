---
title: Welcome to jeeves!
hello: examples/hello.py
hide:
  - toc
  - navigation
---

# :material-bow-tie: Welcome to Jeeves!

=== "uv"

    ```bash
    uv add --dev 'jeeves-shell[all]'
    ```

=== "pip"

    ```bash
    pip install 'jeeves-shell[all]'
    ```

Run `j` in the active project environment, or write `uv run j`.

<div class="grid" markdown>

{{ code("examples/homepage.py", language='python', title='jeeves.py') }}

<div id="termynal" data-ty-startDelay="600">
  <span data-ty="input"> ls</span>
  <span data-ty><a href="jeeves-py" target="_blank">jeeves.py</a></span>
  <span data-ty="input"> j hi</span>
  <span data-ty>Hello <strong>john-connor</strong>!</span>
  <span data-ty>This code is running on: <strong>Cyberdyne T800</strong>!</span>
</div>

</div>

# Features

!!! info inline end ""
    ![A robot butler, the Jeeves mascot](assets/cover-original.png)

<div class="grid cards" markdown>

-   :fontawesome-solid-terminal:{ .lg .middle } __Custom shell commands__

    ---

    Build, lint, test, and deploy your project with commands you define in Python.

-   :material-tools:{ .lg .middle } __`make` → `j`__

    ---

    Single entry point to all your custom commands.

-   :simple-python:{ .lg .middle } __`Makefile` → `jeeves.py`__

    ---

    Write your workflows @ Python programming language.

    [:octicons-arrow-right-24: `jeeves.py`](jeeves-py.md)

-   :material-typewriter:{ .lg .middle } __Based on Typer__

    ---

    Brings documentation, arguments, options, validation & more.

    [:octicons-arrow-right-24: Typer](typer.md)

-   :material-battery:{ .lg .middle } __Batteries__

    ---

    Execute shell commands & format output.

    [:octicons-arrow-right-24: `sh`](sh.md) & [`rich`](rich.md) 

-   :fontawesome-solid-plug:{ .lg .middle } __Plugins__

    ---

    Share your setup among projects.

    [:octicons-arrow-right-24: Plugins](plugins/why.md)

</div>

<h1 style="text-align: center" markdown>
See [:material-file-document-edit: The tutorial](jeeves-py.md){ .md-button } for details :smirk_cat:
</h1>


# :material-phone-in-talk: Let's talk

<div class="grid cards" markdown>

-   :material-bug:{ .lg .middle } __Bug? Feature request?__

    ---

    [:heavy_plus_sign: Submit an issue!](https://github.com/jeeves-sh/jeeves-shell/issues/new)    


-   :fontawesome-solid-ellipsis:{ .lg .middle } __Anything else?__

    ---

    See my site: [:material-web: yeti.sh](https://yeti.sh)    


</div>

<script src="/assets/termynal/termynal.js" data-termynal-container="#termynal"></script>
