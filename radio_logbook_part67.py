# === Stage 67: Версия и список изменений ===
# Project: RadioLogbook
VERSION = "1.0.0"

CHANGELOG = [
    ("1.0.0", "Initial release of RadioLogbook with contact and correspondent entities."),
    ("0.9.0", "Added band support to the QSO entity."),
    ("0.8.0", "Introduced the correspondent entity."),
    ("0.7.0", "Added date and report fields to QSO."),
    ("0.6.0", "Defined the QSO and correspondent data model."),
    ("0.5.0", "Project scaffolding created."),
]


def print_version():
    """Print the current project version."""
    print(VERSION)


def print_changelog():
    """Print the project changelog."""
    print("RadioLogbook changelog:")
    for version, description in CHANGELOG:
        print(f"  {version}: {description}")
