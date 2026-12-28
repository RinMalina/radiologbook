# === Stage 62: Обработка ошибок верхнего уровня ===
# Project: RadioLogbook
import sys
from enum import Enum


class ExitCode(Enum):
    OK = 0
    NO_ENTRY = 1
    DUPLICATE = 2
    BAD_DATE = 3
    BAD_BAND = 4
    INVALID_CALLSIGN = 5
    IO_ERROR = 6
    INTERNAL = 7


def clean_entry(call, band, mode, date):
    try:
        parsed = _parse_call(call)
        _validate_band(band)
        _validate_mode(mode)
        _validate_date(date)
    except ValueError as exc:
        raise
    except (AttributeError, TypeError) as exc:
        raise ValueError("invalid entry fields") from exc
    return ExitCode.OK, parsed


def _parse_call(call):
    if not isinstance(call, str):
        raise ValueError("callsign must be a string")
    if not (1 <= len(call) <= 12):
        raise ValueError("callsign length out of range")
    if not all(c.isalnum() for c in call):
        raise ValueError("callsign contains invalid characters")
    if not call[0].isalpha():
        raise ValueError("callsign must start with a letter")
    return call.upper()


def _validate_band(band):
    if band not in ("160", "80", "40", "20", "15", "10", "6m", "2m", "70cm"):
        raise ValueError("unknown band")


def _validate_mode(mode):
    if mode not in ("CW", "SSB", "FT8", "FT4", "PSK", "RTTY", "AM", "FM", "DMR", "D-STAR"):
        raise ValueError("unknown mode")


def _validate_date(date):
    if not isinstance(date, str):
        raise ValueError("date must be a string")
    try:
        year, month, day = (int(x) for x in date.split("-"))
    except ValueError:
        raise
    if not (1 <= year <= 9999):
        raise ValueError("invalid year")
    if not (1 <= month <= 12):
        raise ValueError("invalid month")
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if month == 2 and (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)):
        days_in_month[1] = 29
    if not (1 <= day <= days_in_month[month - 1]):
        raise ValueError("invalid day")
    return date
