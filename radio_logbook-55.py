# === Stage 55: Тесты запросов ===
# Project: RadioLogbook
from datetime import datetime


def filter_calls(qs, band=None, mode=None, min_rst=None, min_qso=None):
    result = []
    for qso in qs:
        if band and qso.band != band:
            continue
        if mode and qso.mode != mode:
            continue
        if min_rst is not None and qso.rst < min_rst:
            continue
        if min_qso is not None and qso.qso_count < min_qso:
            continue
        result.append(qso)
    return result


def sort_calls(calls, key=None, reverse=False):
    return sorted(calls, key=key, reverse=reverse)


def search_calls(calls, patterns, field="callsign"):
    results = []
    for call in calls:
        value = getattr(call, field, "")
        if all(pattern in str(value) for pattern in patterns):
            results.append(call)
    return results


def group_calls(calls, key_func):
    groups = {}
    for call in calls:
        group_key = key_func(call)
        groups.setdefault(group_key, []).append(call)
    return groups


def top_correspondents(calls, limit=5):
    counts = {}
    for call in calls:
        counts[call.callsign] = counts.get(call.callsign, 0) + 1
    return dict(sorted(counts.items(), key=lambda item: item[1], reverse=True)[:limit])


if __name__ == "__main__":
    sample = [
        QSO(datetime(2024, 1, 15), "20m", "W1AW", 57),
        QSO(datetime(2024, 1, 16), "40m", "DL1ABC", 59),
        QSO(datetime(2024, 1, 17), "20m", "DL1ABC", 57),
        QSO(datetime(2024, 1, 18), "80m", "EA4XYZ", 59),
    ]

    filtered = filter_calls(sample, band="20m")
    sorted_calls = sort_calls(filtered, key=lambda q: q.date)
    searched = search_calls(sample, ["DL1"])
    grouped = group_calls(sample, lambda q: q.band)
    print(searched)
    print(grouped)
    print(top_correspondents(sample))
