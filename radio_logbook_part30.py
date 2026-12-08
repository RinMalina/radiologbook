# === Stage 30: Сериализация ===
# Project: RadioLogbook
FORMAT_VERSION = 1


def serialize_contact(contact):
    record = {
        "type": "contact",
        "version": FORMAT_VERSION,
        "callsign": contact["callsign"],
        "name": contact.get("name"),
        "qso": contact.get("qso"),
    }
    if contact.get("qso") is not None:
        qso = contact["qso"]
        record["qso"] = {
            "date": qso["date"],
            "band": qso["band"],
            "callsign": qso["callsign"],
            "report": qso["report"],
        }
    return record


def serialize_correspondent(correspondent):
    record = {
        "type": "correspondent",
        "version": FORMAT_VERSION,
        "callsign": correspondent["callsign"],
        "name": correspondent.get("name"),
        "qso_count": correspondent.get("qso_count"),
    }
    if correspondent.get("qso") is not None:
        qso = correspondent["qso"]
        record["qso"] = {
            "date": qso["date"],
            "band": qso["band"],
            "callsign": qso["callsign"],
            "report": qso["report"],
        }
    return record


def deserialize_record(record):
    if record.get("version") != FORMAT_VERSION:
        raise ValueError("unsupported format version")
    qso = record.get("qso")
    if qso is not None:
        qso = {
            "date": qso["date"],
            "band": qso["band"],
            "callsign": qso["callsign"],
            "report": qso["report"],
        }
    if record["type"] == "contact":
        return {
            "type": "contact",
            "callsign": record["callsign"],
            "name": record.get("name"),
            "qso": qso,
        }
    if record["type"] == "correspondent":
        return {
            "type": "correspondent",
            "callsign": record["callsign"],
            "name": record.get("name"),
            "qso_count": record.get("qso_count"),
            "qso": qso,
        }
    raise ValueError("unknown record type")


def serialize_contacts(contacts):
    records = []
    for contact in contacts:
        records.append(serialize_contact(contact))
    return records


def deserialize_contacts(records):
    contacts = []
    for record in records:
        contacts.append(deserialize_record(record))
    return contacts
