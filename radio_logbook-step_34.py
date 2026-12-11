# === Stage 34: Миграции схемы ===
# Project: RadioLogbook
from datetime import date


class MigrationError(Exception):
    pass


def apply_migration(migration, data):
    return migration(data)


def migrate_from_1_to_2(data):
    for entry in data:
        if not entry.get("report"):
            entry["report"] = "QSL received"
    return data


def migrate_from_2_to_3(data):
    for entry in data:
        entry.setdefault("band", None)
    return data


def migrate_from_3_to_4(data):
    for entry in data:
        if entry.get("date") is None:
            entry["date"] = date.today()
    return data


def migrate_from_4_to_5(data):
    for entry in data:
        if not entry.get("call_sign"):
            entry["call_sign"] = "UNKNOWN"
    return data


MIGRATION_CHAIN = [
    migrate_from_1_to_2,
    migrate_from_2_to_3,
    migrate_from_3_to_4,
    migrate_from_4_to_5,
]


def migrate(data):
    current = data
    for migration in MIGRATION_CHAIN:
        current = migration(current)
    return current


def migrate_to_version(data, target_version):
    if target_version < 1:
        raise MigrationError("target version must be at least 1")
    if target_version > len(MIGRATION_CHAIN):
        raise MigrationError("unknown target version")
    for migration in MIGRATION_CHAIN[:target_version - 1]:
        data = migration(data)
    return data
