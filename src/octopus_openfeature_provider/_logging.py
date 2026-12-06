"""The logger the provider's components write to."""

import logging


def logger_or_module_logger(
    logger: logging.Logger | None, module_name: str
) -> logging.Logger:
    """The logger from the configuration, or the module's own.

    A module's own logger is a child of the `octopus_openfeature_provider`
    logger, which has a null handler, so the provider stays silent unless the
    application configures logging.
    """
    return logger if logger is not None else logging.getLogger(module_name)
