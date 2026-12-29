---
title: def _hidden()
hidden: examples/hidden.py
hide:
  - toc
---

# :material-eye-off: `def _hidden()` functions

If the name of a function starts with an underscore, the function does _not_ become a command.

That is useful for helper functions.

{{ code(page.meta.hidden, language='python', title='jeeves.py') }}

⇒

{{ j(page.meta.hidden, environment={'JEEVES_DISABLE_PLUGINS': 'true'}) }}
