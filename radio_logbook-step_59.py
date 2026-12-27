# === Stage 59: Замеры производительности ===
# Project: RadioLogbook
import time


def build_demo_records(n):
    """Create n sample logbook entries for benchmarking."""
    callsigns = [
        "RA3AA", "UA0ABC", "DL1234", "G3XYZ", "F5ABC",
        "RU2XYZ", "SV1ABC", "OZ1XYZ", "LA4ABC", "SM5XYZ",
    ]
    bands = ["160m", "80m", "40m", "20m", "15m", "10m"]
    modes = ["SSB", "CW", "FT8", "PSK31", "RTTY"]
    records = []
    base = time.mktime((2024, 1, 1, 0, 0, 0, 0, 0, -1))
    for i in range(n):
        date = time.strftime("%Y-%m-%d", time.localtime(base + i * 3600))
        band = bands[i % len(bands)]
        mode = modes[i % len(modes)]
        callsign = callsigns[i % len(callsigns)]
        report = (59 - (i % 20))
        records.append({
            "date": date,
            "band": band,
            "mode": mode,
            "callsign": callsign,
            "report": report,
        })
    return records


def benchmark_search(records):
    """Time a linear search for a callsign across all records."""
    start = time.perf_counter()
    found = []
    for rec in records:
        if rec["callsign"] == "UA0ABC":
            found.append(rec)
    elapsed = time.perf_counter() - start
    return elapsed, len(found)


def benchmark_sort(records):
    """Time sorting records by date."""
    start = time.perf_counter()
    sorted_records = sorted(records, key=lambda r: r["date"])
    elapsed = time.perf_counter() - start
    return elapsed, sorted_records


def benchmark_group_by_band(records):
    """Time grouping records by band using a dict."""
    start = time.perf_counter()
    groups = {}
    for rec in records:
        groups.setdefault(rec["band"], []).append(rec)
    elapsed = time.perf_counter() - start
    return elapsed, groups


if __name__ == "__main__":
    n = 1000
    records = build_demo_records(n)
    search_time, search_count = benchmark_search(records)
    sort_time, sorted_records = benchmark_sort(records)
    group_time, groups = benchmark_group_by_band(records)
    print(f"Records: {n}")
    print(f"Search callsign 'UA0ABC': {search_time * 1000:.3f} ms, found {search_count}")
    print(f"Sort by date: {sort_time * 1000:.3f} ms")
    print(f"Group by band: {group_time * 1000:.3f} ms, bands: {len(groups)}")
