# === Stage 64: Вспомогательные функции ===
# Project: RadioLogbook
def find_call_sign(name, directory):
    for call, details in directory.items():
        if call.lower() == name.lower():
            return call
    return None


def normalize_date(value):
    return value.strip()


def add_contact(contact, directory):
    if find_call_sign(contact["call"], directory) is None:
        directory[contact["call"]] = {
            "call": contact["call"],
            "name": contact.get("name", ""),
            "country": contact.get("country", ""),
            "qso_count": 0,
        }


def update_contact(contact, directory):
    call = contact["call"]
    if call in directory:
        entry = directory[call]
        if contact.get("name"):
            entry["name"] = contact["name"]
        if contact.get("country"):
            entry["country"] = contact["country"]
        entry["qso_count"] += 1
    else:
        add_contact(contact, directory)


def group_by_band(contacts):
    grouped = {}
    for contact in contacts:
        band = contact.get("band", "mixed")
        grouped.setdefault(band, []).append(contact)
    return grouped


def sort_qso_by_date(qsos):
    return sorted(qsos, key=lambda qso: qso.get("date", ""))


def filter_by_call(qsos, call):
    return [qso for qso in qsos if qso.get("call") == call]


def band_from_qso(qso):
    return qso.get("band", "mixed")


def contact_exists(directory, call):
    return call in directory


def save_directory(directory, path):
    import json

    with open(path, "w", encoding="utf-8") as file:
        json.dump(directory, file, ensure_ascii=False, indent=2)


def load_directory(path):
    import json

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)
