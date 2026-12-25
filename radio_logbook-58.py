# === Stage 58: Проверки на случайных данных ===
# Project: RadioLogbook
import random


def generate_random_callsign():
    prefixes = ["AB", "AC", "AE", "DL", "EA", "F", "G3", "I", "JA", "K", "LU", "OE", "PY", "RU", "S5", "UA", "W", "ZL", "9H4", "5L5"]
    suffixes = [str(n) for n in range(10, 1000)]
    return random.choice(prefixes) + random.choice(suffixes)


def generate_random_band():
    bands = [
        "160m", "80m", "60m", "40m", "30m", "20m", "17m", "15m",
        "12m", "10m", "6m", "2m", "70cm", "23cm",
    ]
    return random.choice(bands)


def generate_random_date(days_ago_max=365):
    year = random.randint(2020, 2024)
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    return f"{year:04d}-{month:02d}-{day:02d}"


def generate_random_report():
    reports = [
        "559 73", "579 73", "574", "557", "579", "559",
        "RST 599", "59 59 59", "RST 557", "599/599",
    ]
    return random.choice(reports)


def generate_random_qso(seed_value, count):
    random.seed(seed_value)
    qso_list = []
    for _ in range(count):
        callsign = generate_random_callsign()
        band = generate_random_band()
        date = generate_random_date()
        report = generate_random_report()
        qso_list.append({
            "date": date,
            "band": band,
            "callsign": callsign,
            "report": report,
        })
    return qso_list


def validate_date(date_str):
    parts = date_str.split("-")
    if len(parts) != 3:
        return False
    try:
        year = int(parts[0])
        month = int(parts[1])
        day = int(parts[2])
    except ValueError:
        return False
    if not (2000 <= year <= 2100):
        return False
    if not (1 <= month <= 12):
        return False
    if not (1 <= day <= 28):
        return False
    return True


def validate_band(band):
    valid_bands = {
        "160m", "80m", "60m", "40m", "30m", "20m", "17m", "15m",
        "12m", "10m", "6m", "2m", "70cm", "23cm",
    }
    return band in valid_bands


def validate_callsign(callsign):
    prefixes = ["AB", "AC", "AE", "DL", "EA", "F", "G3", "I", "JA", "K", "LU", "OE", "PY", "RU", "S5", "UA", "W", "ZL", "9H4", "5L5"]
    suffixes = [str(n) for n in range(10, 1000)]
    valid_callsign = False
    for prefix in prefixes:
        for suffix in suffixes:
            if callsign == prefix + suffix:
                valid_callsign = True
                break
        if valid_callsign:
            break
    return valid_callsign


def validate_report(report):
    valid_reports = [
        "559 73", "579 73", "574", "557", "579", "559",
        "RST 599", "59 59 59", "RST 557", "599/599",
    ]
    return report in valid_reports


def validate_qso(qso):
    return (
        validate_date(qso["date"])
        and validate_band(qso["band"])
        and validate_callsign(qso["callsign"])
        and validate_report(qso["report"])
    )


def check_random_data(seed_value, count):
    qso_list = generate_random_data(seed_value, count)
    invalid_count = 0
    for qso in qso_list:
        if not validate_qso(qso):
            invalid_count += 1
    return invalid_count, len(qso_list)


if __name__ == "__main__":
    invalid, total = check_random_data(42, 100)
    print(f"Invalid QSOS: {invalid} / {total}")
