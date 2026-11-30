# === Stage 17: Общая сводка ===
# Project: RadioLogbook
from collections import Counter
from datetime import datetime


def summarize_connections(connections):
    """Return a summary dict: total count, band distribution, and latest records."""
    if not connections:
        return {
            "total": 0,
            "by_band": {},
            "latest": [],
        }

    band_distribution = Counter(
        connection["band"] for connection in connections
    )
    sorted_bands = dict(
        sorted(band_distribution.items(), key=lambda item: item[1], reverse=True)
    )

    latest_records = sorted(
        connections,
        key=lambda c: (c["date"], c["callsign"]),
    )[-10:]

    return {
        "total": len(connections),
        "by_band": sorted_bands,
        "latest": latest_records,
    }


def format_band_distribution(band_distribution):
    """Format band distribution as a readable string."""
    if not band_distribution:
        return "No contacts by band."

    lines = []
    for band, count in band_distribution.items():
        lines.append(f"  {band:<15} {count:>3}")
    return "\n".join(lines)


def print_summary(summary):
    """Print a formatted summary of the radio logbook connections."""
    print("=" * 50)
    print("RADIO LOGBOOK SUMMARY")
    print("=" * 50)
    print(f"Total connections: {summary['total']}")
    print("\nDistribution by band:")
    print(format_band_distribution(summary["by_band"]))
    print("\nLatest 10 records:")
    if summary["latest"]:
        for record in summary["latest"]:
            print(
                f"  {record['date']}  {record['band']:<15} "
                f"{record['callsign']}  {record.get('report', '')}"
            )
    else:
        print("  No records available.")
    print("=" * 50)
