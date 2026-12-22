# === Stage 50: Шаблоны записей ===
# Project: RadioLogbook
from dataclasses import dataclass, field
from typing import TypeVar, Generic, Type


@dataclass
class Contact:
    date: str = ""
    band: str = ""
    callsign: str = ""
    report: str = ""


T = TypeVar("T")


class RecordTemplate(Generic[T]):
    def __init__(self, fields: dict[str, object] | None = None):
        self._fields: dict[str, object] = dict(fields) if fields else {}

    def __call__(self, **overrides: object) -> Contact:
        merged = {**self._fields, **overrides}
        return Contact(**merged)


def make_contact_template(**defaults: object) -> RecordTemplate:
    return RecordTemplate(defaults)


def apply_template(template: RecordTemplate, **overrides: object) -> Contact:
    return template(**overrides)


if __name__ == "__main__":
    base = make_contact_template(date="2024-05-01", band="20m")
    quick = base(callsign="DL1ABC", report="59")
    overridden = apply_template(base, callsign="DL9XYZ", date="2024-05-02")

    print(quick)
    print(overridden)
