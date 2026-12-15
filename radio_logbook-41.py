# === Stage 41: Журнал действий ===
# Project: RadioLogbook
import logging
import sys
from typing import Optional, TextIO


class LogConfig:
    """Factory for creating and configuring logging facilities."""

    @staticmethod
    def get_logger(name: str) -> logging.Logger:
        """Return a logger with the RadioLogbook namespace prefix."""
        return logging.getLogger(f"radiologbook.{name}")

    @staticmethod
    def configure(
        level: int,
        handlers: Optional[list] = None,
        format_string: Optional[str] = None,
        stream: Optional[TextIO] = None,
    ) -> None:
        """Configure logging level, handlers and format globally.

        Args:
            level: Numeric logging level (e.g. logging.INFO).
            handlers: Optional list of logging.Handler instances.
            format_string: Optional custom format template.
            stream: Optional output stream for StreamHandler.
        """
        root = logging.getLogger()
        root.setLevel(level)

        if format_string is None:
            format_string = (
                "%(asctime)s [%(levelname)-8s] %(name)s: %(message)s"
            )

        if handlers is None:
            stream = stream or sys.stdout
            handlers = [logging.StreamHandler(stream)]

        formatter = logging.Formatter(format_string)
        for handler in handlers:
            handler.setLevel(level)
            handler.setFormatter(formatter)
            root.addHandler(handler)

    @staticmethod
    def disable() -> None:
        """Remove all handlers from the root logger."""
        root = logging.getLogger()
        for handler in list(root.handlers):
            root.removeHandler(handler)
        root.setLevel(logging.NOTSET)
