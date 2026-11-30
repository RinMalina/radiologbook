# === Stage 18: Недельный отчёт ===
# Project: RadioLogbook
from datetime import datetime


def _parse_date(value):
    for fmt in ("%Y-%m-%d", "%Y-%m-%d %H:%M:%S", "%Y/%m/%d"):
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    return None


def _format_value(value):
    if value is None:
        return ""
    return str(value)


def build_weekly_report(connections, reference_date=None):
    """
    Build a weekly report from a list of connection records.

    Each connection is a dict with keys:
      date       -> str or datetime.date (the QSO date)
      band       -> str (e.g. "20m", "40m", "HF", "VHF")
      callsign   -> str (the correspondent callsign)
      report     -> str (operator's report / RST)

    The report covers the Monday-to-Sunday week containing reference_date.
    reference_date defaults to today.

    Returns a list of str lines forming the text table.
    """
    if reference_date is None:
        reference_date = datetime.now().date()

    monday = reference_date - (reference_date - datetime.MONDAY).days
    sunday = monday + datetime.timedelta(days=6)

    week_dates = set()
    for day in range(7):
        week_dates.add(monday + datetime.timedelta(days=day))

    stats = {}
    for conn in connections:
        parsed = _parse_date(conn.get("date"))
        if parsed is None or parsed not in week_dates:
            continue
        callsign = _format_value(conn.get("callsign"))
        band = _format_value(conn.get("band"))
        report = _format_value(conn.get("report"))
        key = callsign
        stats.setdefault(key, {"count": 0, "bands": set(), "reports": []})
        stats[key]["count"] += 1
        if band:
            stats[key]["bands"].add(band)
        stats[key]["reports"].append(report)

    lines = []
    lines.append("RadioLogbook - Weekly Report")
    lines.append("=" * 60)
    lines.append(f"Week of {monday.isoformat()} to {sunday.isoformat()}")
    lines.append("")
    lines.append(f"{'Correspondent':<20}{'QSOs':>6}{'Bands':>10}")
    lines.append("-" * 60)

    for callsign in sorted(stats.keys()):
        data = stats[callsign]
        bands = ", ".join(sorted(data["bands"])) if data["bands"] else "-"
        lines.append(f"{callsign:<20}{data['count']:>6}{bands:>10}")

    lines.append("-" * 60)
    total_qso = sum(data["count"] for data in stats.values())
    lines.append(f"{'TOTAL':<20}{total_qso:>6}{'-':>10}")

    return lines


def print_weekly_report(connections, reference_date=None):
    """
    Print a weekly report to standard output.

    connections: iterable of connection dict records.
    reference_date: optional anchor date (defaults to today).
    """
    for line in build_weekly_report(connections, reference_date):
        print(line)
