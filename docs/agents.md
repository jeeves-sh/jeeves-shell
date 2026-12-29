---
title: AI agents
hide:
  - toc
---

# :material-robot: AI agents

The `jeeves` [skill](https://agentskills.io) teaches AI coding agents, such as [:simple-claude: Claude Code](https://claude.com/product/claude-code), to write Jeeves commands. Install it in the directory of your project:

```shell
npx skills add jeeves-sh/jeeves-shell --skill jeeves
```

`npx` comes with [:simple-nodedotjs: Node.js](https://nodejs.org). To install the skill for all your projects, add `-g`.

Then ask your agent, for example:

> Add a `j` command that builds the documentation.

The skill tells the agent to:

* write commands in a [`jeeves` package](advanced/jeeves-package.md), or in [`jeeves.py`](jeeves-py.md) if one file is enough,
* call other programs with [`sh`](sh.md),
* configure [:simple-ruff: Ruff](https://docs.astral.sh/ruff/) to reject `subprocess`,
* publish reusable commands as a [plugin](plugins/why.md).

See [:fontawesome-brands-github: `SKILL.md`](https://github.com/jeeves-sh/jeeves-shell/blob/master/skills/jeeves/SKILL.md) for the full text.
