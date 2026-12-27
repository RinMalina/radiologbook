# === Stage 61: Генератор демо-данных ===
# Project: RadioLogbook
import random
import datetime

BANDS = [
    "160m", "80m", "40m", "20m", "15m", "10m",
    "6m", "2m", "70cm", "23cm",
]

CALL_PREFIXES = ["RU", "UA", "UZ", "SP", "LY", "OK", "DL", "G3", "VK", "JA"]

QSO_COMMENT_POOL = [
    "CQ DX", "FT8", "FT4", "CW", "SSB", "PSK", "RTTY", "WSPR", "JS8Call",
    "QSO Party", "Contest", "DX Contest", "Contest: CQ WW CW", "Contest: CQ WW SSB",
    "Contest: DX CW", "Contest: CQ FT8", "Contest: WSPR", "Contest: JS8Call",
    "Contest: CQ WPX CW", "Contest: CQ WW SSB", "Contest: CQ FT8",
]


def _random_call(rng):
    prefix = rng.choice(CALL_PREFIXES)
    return prefix + "".join(rng.randint(0, 9) for _ in range(rng.randint(1, 4)))


def generate_contacts(rng, count, start_date, end_date):
    if start_date > end_date:
        raise ValueError("start_date must not be after end_date")

    contacts = []
    current = start_date
    while len(contacts) < count and current <= end_date:
        band = rng.choice(BANDS)
        call = _random_call(rng)
        report = rng.randint(20, 99)
        srx = rng.randint(20, 99)
        pxr = rng.randint(20, 99)
        pyr = rng.randint(20, 99)
        comment = rng.choice(QSO_COMMENT_POOL)
        contacts.append({
            "date": current.strftime("%Y-%m-%d"),
            "band": band,
            "call": call,
            "report": report,
            "srx": srx,
            "pxr": pxr,
            "pyr": pyr,
            "comment": comment,
        })
        current += datetime.timedelta(days=rng.randint(1, 14))
    return contacts


def generate_contacts_with_dates(rng, count, start_date, end_date):
    if start_date > end_date:
        raise ValueError("start_date must not be after end_date")

    contacts = []
    current = start_date
    while len(contacts) < count and current <= end_date:
        band = rng.choice(BANDS)
        call = _random_call(rng)
        report = rng.randint(20, 99)
        srx = rng.randint(20, 99)
        pxr = rng.randint(20, 99)
        pyr = rng.randint(20, 99)
        comment = rng.choice(QSO_COMMENT_POOL)
        contacts.append({
            "date": current.strftime("%Y-%m-%d"),
            "band": band,
            "call": call,
            "report": report,
            "srx": srx,
            "pxr": pxr,
            "pyr": pyr,
            "comment": comment,
        })
        current += datetime.timedelta(days=rng.randint(1, 14))
    return contacts


def generate_correspondents(contacts):
    seen = {}
    for contact in contacts:
        call = contact["call"]
        if call not in seen:
            seen[call] = {"call": call, "country": "Unknown"}
    return list(seen.values())


def generate_dataset(seed, count, start_date, end_date):
    rng = random.Random(seed)
    contacts = generate_contacts(rng, count, start_date, end_date)
    correspondents = generate_correspondents(contacts)
    return {"seed": seed, "contacts": contacts, "correspondents": correspondents}
