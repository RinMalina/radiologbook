# === Stage 31: Сохранение в файл ===
# Project: RadioLogbook
import json
import os
import tempfile

SAVE_PATH = "radiologbook.json"


def save_state(state, path=SAVE_PATH):
    """Atomically persist the logbook state to a local JSON file."""
    directory = os.path.dirname(path) or "."
    base = os.path.basename(path)
    fd, tmp_path = tempfile.mkstemp(prefix=".radiologbook-", suffix="." + base, dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            json.dump(state, tmp_file, ensure_ascii=False, indent=2)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise


def load_state(path=SAVE_PATH, default=None):
    """Load the logbook state from disk, returning a copy on success."""
    if not os.path.exists(path):
        return default if default is not None else {}
    with open(path, "r", encoding="utf-8") as log_file:
        return json.load(log_file)


def delete_state(path=SAVE_PATH):
    """Remove the local state file if it exists."""
    if os.path.exists(path):
        os.remove(path)
