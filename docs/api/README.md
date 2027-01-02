# Blake and Jiang API reference

Run `python scripts/check_api_docs.py --write` to refresh the public declarations
and `python scripts/check_api_docs.py` to check them against the source.

Use [the development guide](../development.md) to install dependencies and
run the project from its checkout. Its command-line entry points are Python
modules. The repository does not define an HTTP service.

| Interface | Purpose |
| --- | --- |
| [Analysis and figure production](commands-and-rendering.md) | Command invocations, Python entry points, generated files, and render helpers. |
| [Research models](models.md) | Python interfaces for the convergence analysis, quotations, fourfold model, numerical metrics, and manuscript data. |
| [Logging](../../infrastructure/core/logging/utils.py) | Internal standard-library logger factory used by model modules and commands. |

`infrastructure.core.logging.utils.get_logger(name=None)` returns a standard
library logger for the supplied name or `blake_jiang`. On the first call, the
standalone implementation adds a timestamped stream handler and sets the root
level to INFO if the application has installed no root handlers.
