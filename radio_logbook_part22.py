# === Stage 22: Топ записей ===
# Project: RadioLogbook
from collections import Counter


def top_callsigns_by_band(connections, band, n=10):
    counts = Counter(
        connection["callsign"]
        for connection in connections
        if connection["band"] == band
    )
    return counts.most_common(n)


def top_callsigns_by_mode(connections, mode, n=10):
    counts = Counter(
        connection["callsign"]
        for connection in connections
        if connection["mode"] == mode
    )
    return counts.most_common(n)


def top_callsigns_by_qth(connections, qth, n=10):
    counts = Counter(
        connection["callsign"]
        for connection in connections
        if connection["qth"] == qth
    )
    return counts.most_common(n)


def top_callsigns_by_date(connections, date, n=10):
    counts = Counter(
        connection["callsign"]
        for connection in connections
        if connection["date"] == date
    )
    return counts.most_common(n)


def top_callsigns(connections, field, n=10):
    counts = Counter(
        connection[field] for connection in connections
    )
    return counts.most_common(n)


def top_callsigns_by_band_and_mode(connections, band, mode, n=10):
    counts = Counter(
        connection["callsign"]
        for connection in connections
        if connection["band"] == band and connection["mode"] == mode
    )
    return counts.most_common(n)


def top_correspondents(connections, n=10):
    counts = Counter(
        connection["callsign"] for connection in connections
    )
    return counts.most_common(n)


def top_correspondents_by_band(connections, band, n=10):
    counts = Counter(
        connection["callsign"]
        for connection in connections
        if connection["band"] == band
    )
    return counts.most_common(n)


def top_correspondents_by_mode(connections, mode, n=10):
    counts = Counter(
        connection["callsign"]
        for connection in connections
        if connection["mode"] == mode
    )
    return counts.most_common(n)


def top_correspondents_by_date(connections, date, n=10):
    counts = Counter(
        connection["callsign"]
        for connection in connections
        if connection["date"] == date
    )
    return counts.most_common(n)
