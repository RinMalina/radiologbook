# === Stage 32: Загрузка из файла ===
# Project: RadioLogbook
import json
from datetime import datetime


class RadioLogbookState:
    def __init__(self):
        self.contacts = []
        self.correspondents = {}

    @classmethod
    def load(cls, path):
        state = cls()
        try:
            with open(path, "r", encoding="utf-8") as handle:
                data = json.load(handle)
        except FileNotFoundError:
            return state, "missing"
        except (json.JSONDecodeError, UnicodeDecodeError, OSError) as error:
            return state, "corrupt"
        if isinstance(data, dict):
            state.contacts = data.get("contacts", [])
            state.correspondents = data.get("correspondents", {})
        return state, "ok"

    def to_dict(self):
        return {
            "contacts": self.contacts,
            "correspondents": self.correspondents,
        }

    def save(self, path):
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(self.to_dict(), handle, ensure_ascii=False, indent=2)


def parse_contact(raw):
    if not isinstance(raw, dict):
        return None
    try:
        date = datetime.strptime(raw["date"], "%Y-%m-%d").date()
    except (KeyError, ValueError):
        return None
    return {
        "date": date.isoformat(),
        "band": raw.get("band", ""),
        "callsign": raw.get("callsign", ""),
        "report": raw.get("report", ""),
    }


def parse_correspondent(raw):
    if not isinstance(raw, dict) or not raw.get("callsign"):
        return None
    return {"callsign": raw["callsign"], "name": raw.get("name", "")}


def sanitize(data):
    contacts = [parse_contact(item) for item in data.get("contacts", [])]
    contacts = [contact for contact in contacts if contact]
    correspondents = {}
    for raw in data.get("correspondents", {}):
        correspondent = parse_correspondent(raw)
        if correspondent:
            correspondents[correspondent["callsign"]] = correspondent["name"]
    state = RadioLogbookState()
    state.contacts = contacts
    state.correspondents = correspondents
    return state
