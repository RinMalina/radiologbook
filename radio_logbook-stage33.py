# === Stage 33: Восстановление из копии ===
# Project: RadioLogbook
import json
import os
import datetime


class BackupError(Exception):
    pass


class StructureMismatchError(BackupError):
    pass


REQUIRED_RECORD_KEYS = ("timestamp", "band", "callsign", "qso")
REQUIRED_CALLSIGN_KEYS = ("callsign", "name")
REQUIRED_BAND_KEYS = ("band", "hz_min", "hz_max")


def _validate_band(band):
    if not isinstance(band, dict):
        raise StructureMismatchError("band must be a dict")
    for key in REQUIRED_BAND_KEYS:
        if key not in band:
            raise StructureMismatchError("band missing key: " + key)
    if not isinstance(band["hz_min"], (int, float)) or not isinstance(band["hz_max"], (int, float)):
        raise StructureMismatchError("band frequency fields must be numbers")
    if band["hz_min"] > band["hz_max"]:
        raise StructureMismatchError("band hz_min exceeds hz_max")


def _validate_callsign(callsign):
    if not isinstance(callsign, dict):
        raise StructureMismatchError("callsign must be a dict")
    for key in REQUIRED_CALLSIGN_KEYS:
        if key not in callsign:
            raise StructureMismatchError("callsign missing key: " + key)
    if not isinstance(callsign["callsign"], str) or not isinstance(callsign["name"], str):
        raise StructureMismatchError("callsign callsign/name must be strings")


def _validate_record(record):
    for key in REQUIRED_RECORD_KEYS:
        if key not in record:
            raise StructureMismatchError("record missing key: " + key)
    if not isinstance(record["timestamp"], datetime.datetime):
        raise StructureMismatchError("record timestamp must be a datetime")
    if record["band"] == "":
        raise StructureMismatchError("record band must not be empty")
    if not isinstance(record["callsign"], dict):
        raise StructureMismatchError("record callsign must be a dict")
    _validate_band(record["band"])
    _validate_callsign(record["callsign"])


def restore_from_backup(path):
    if not os.path.exists(path):
        raise BackupError("backup file not found: " + path)
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (json.JSONDecodeError, OSError) as exc:
        raise BackupError("failed to read backup: " + str(exc))
    if not isinstance(data, list):
        raise StructureMismatchError("backup root must be a list")
    for index, record in enumerate(data):
        _validate_record(record)
    return data
