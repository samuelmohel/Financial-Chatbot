from __future__ import annotations
import logging
from rich.logging import RichHandler

def get_logger(name: str, level: str = "INFO") -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(level.upper())
        handler = RichHandler(rich_tracebacks=True, show_time=True, show_level=True, show_path=False)
        fmt = logging.Formatter("%(message)s")
        handler.setFormatter(fmt)
        logger.addHandler(handler)
    return logger
