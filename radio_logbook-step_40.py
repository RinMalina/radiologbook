# === Stage 40: Настройки из окружения ===
# Project: RadioLogbook
import os
from typing import Any, Dict, Optional


PROJECT_PREFIX = "RADIOLOGBOOK_"


class Settings:
    """Container for project settings loaded from environment variables."""

    def __init__(self) -> None:
        self._data: Dict[str, Any] = {}

    def load(self, prefix: str = PROJECT_PREFIX) -> "Settings":
        """Load settings from environment variables with the given prefix.

        Each environment variable is expected to be prefixed with ``prefix``
        and an underscore. The remaining part of the name forms the key,
        with dashes converted to underscores.

        Values are parsed according to their type:
        - ``BOOL`` suffix -> boolean (``true``/``false``)
        - ``INT`` suffix -> integer
        - ``FLOAT`` suffix -> float
        - ``LIST`` suffix -> comma-separated list of strings
        - otherwise -> string
        """
        self._data = {}

        for key, value in os.environ.items():
            if not key.startswith(prefix):
                continue
            suffix = key[len(prefix):]
            if not suffix:
                continue
            name = suffix.replace("-", "_")

            if suffix.startswith("BOOL"):
                self._data[name] = self._parse_bool(value)
            elif suffix.startswith("INT"):
                self._data[name] = self._parse_int(value)
            elif suffix.startswith("FLOAT"):
                self._data[name] = self._parse_float(value)
            elif suffix.startswith("LIST"):
                self._data[name] = self._parse_list(value)
            else:
                self._data[name] = value

        return self

    @staticmethod
    def _parse_bool(value: Optional[str]) -> bool:
        return value.strip().lower() in {"true", "1", "yes", "on"}

    @staticmethod
    def _parse_int(value: Optional[str]) -> int:
        return int(value.strip())

    @staticmethod
    def _parse_float(value: Optional[str]) -> float:
        return float(value.strip())

    @staticmethod
    def _parse_list(value: Optional[str]) -> list:
        if not value:
            return []
        return [item.strip() for item in value.split(",") if item.strip()]

    def get(self, key: str, default: Any = None) -> Any:
        """Return the value for ``key`` or ``default`` if not present."""
        return self._data.get(key, default)

    def as_dict(self) -> Dict[str, Any]:
        """Return a copy of all settings as a dictionary."""
        return dict(self._data)

    def __contains__(self, key: str) -> bool:
        return key in self._data

    def __repr__(self) -> str:
        return f"Settings({self.as_dict()!r})"
