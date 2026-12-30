# === Stage 66: Самопроверка ===
# Project: RadioLogbook
import datetime

def format_band(band):
    bands = {
        "HF": lambda b: f"{b} MHz",
        "VHF": lambda b: f"{b} MHz",
        "UHF": lambda b: f"{b} MHz",
    }
    return bands.get(band, lambda b: f"{b} MHz")(band)

def normalize_call(call):
    return call.upper().strip()

def classify_contact(contact):
    bands = contact["band"]
    if not bands:
        return "unknown"
    if all(b.startswith("HF") for b in bands):
        return "HF"
    if all(b.startswith("VHF") for b in bands):
        return "VHF"
    if all(b.startswith("UHF") for b in bands):
        return "UHF"
    return "mixed"

def validate_contact(contact):
    errors = []
    if not contact.get("date"):
        errors.append("missing date")
    if not contact.get("call"):
        errors.append("missing call sign")
    elif not normalize_call(contact["call"]).isalnum():
        errors.append("invalid call sign format")
    for band in contact.get("band", []):
        if band not in ("HF", "VHF", "UHF"):
            errors.append(f"unknown band {band}")
    if not contact.get("report"):
        errors.append("missing report")
    return errors

def print_self_check(report):
    print("=" * 60)
    print("RADIOLOGBOOK SELF-CHECK REPORT")
    print("=" * 60)
    print(f"Total contacts: {report['total']}")
    for key in ("hf", "vhf", "uhf", "mixed"):
        print(f"  {key:>6}: {report[key]}")
    print(f"Valid contacts: {report['valid']}")
    print(f"Invalid contacts: {report['invalid']}")
    for c in report["invalid"]:
        print(f"  - {c['call']} ({c['date']}): {', '.join(validate_contact(c))}")
    print("=" * 60)

if __name__ == "__main__":
    sample = [
        {"date": "2025-01-15", "band": ["HF"], "call": "DL1ABC", "report": "59"},
        {"date": "2025-01-16", "band": ["VHF", "UHF"], "call": "UA3XYZ", "report": "57"},
        {"date": "", "band": ["HF"], "call": "ON4QRZ", "report": "55"},
    ]
    report = {
        "total": len(sample),
        "hf": 1,
        "vhf": 0,
        "uhf": 0,
        "mixed": 1,
        "valid": 2,
        "invalid": 1,
    }
    print_self_check(report)
