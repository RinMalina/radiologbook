# === Stage 63: Система плагинов ===
# Project: RadioLogbook
# RadioLogbook - Step 63: Simple plugin system with an extension registry.
# A self-contained module: own imports and helper definitions, standard library only.

from collections.abc import Callable
from typing import Any, Dict, List, TypeVar

F = TypeVar("F", bound=Callable[..., Any])


class ExtensionRegistry:
    """Holds named extensions (functions) and invokes them in insertion order."""

    def __init__(self) -> None:
        self._extensions: Dict[str, Callable[..., Any]] = {}

    def register(self, name: str, func: Callable[..., Any]) -> None:
        self._extensions[name] = func

    def has(self, name: str) -> bool:
        return name in self._extensions

    def __call__(self, name: str, *args: Any, **kwargs: Any) -> Any:
        if name not in self._extensions:
            raise KeyError(f"Unknown extension: {name!r}")
        return self._extensions[name](*args, **kwargs)

    def names(self) -> List[str]:
        return list(self._extensions.keys())


def register_extension(registry: ExtensionRegistry, func: F) -> F:
    """Decorator that adds a function to the given registry under its name."""
    registry.register(func.__name__, func)
    return func


def create_registry() -> ExtensionRegistry:
    return ExtensionRegistry()


def list_extensions(registry: ExtensionRegistry) -> List[str]:
    return sorted(registry.names())


def call_extension(registry: ExtensionRegistry, name: str, *args: Any, **kwargs: Any) -> Any:
    return registry(name, *args, **kwargs)


def has_extension(registry: ExtensionRegistry, name: str) -> bool:
    return registry.has(name)


def add_builtin_extensions(registry: ExtensionRegistry) -> None:
    """Sample built-ins showing how extensions plug into the logbook."""

    @register_extension(registry)
    def summarize_band(band: str) -> str:
        return f"Band {band}: use this extension to summarize activity."

    @register_extension(registry)
    def confirm_call(signals: str, call: str) -> str:
        return f"QSL confirmed {call} with signals {signals}."


def main() -> None:
    registry = create_registry()
    add_builtin_extensions(registry)

    print("Registered extensions:", list_extensions(registry))
    print("Has 'summarize_band':", has_extension(registry, "summarize_band"))
    print(call_extension(registry, "summarize_band", "20m"))
    print(call_extension(registry, "confirm_call", "559", "W1AW"))
    print("Missing extension:", end=" ")
    try:
        call_extension(registry, "no_such_extension")
    except KeyError as exc:
        print(exc)


if __name__ == "__main__":
    main()
