# === Stage 25: Сравнение периодов ===
# Project: RadioLogbook
from datetime import date


def _normalize_period(period):
    """Return (start, end) as date or None if the period cannot be resolved."""
    if period is None:
        return None
    if isinstance(period, tuple):
        start, end = period
        return (date.fromisoformat(start.strip()), date.fromisoformat(end.strip()))
    if isinstance(period, str):
        try:
            start, end = period.split(" - ")
            return (date.fromisoformat(start.strip()), date.fromisoformat(end.strip()))
        except ValueError:
            return None
    return None


def compare_periods(logbook, period_a, period_b, key="callsign"):
    """Compare two periods by key metrics.

    Args:
        logbook: object exposing ``entries`` (a list of QSO dictionaries).
        period_a, period_b: "YYYY-MM-DD" or "YYYY-MM-DD - YYYY-MM-DD".
        key: metric name to compare, one of "callsigns", "contacts", "bands".

    Returns:
        dict with keys period_a, period_b, metric, value_a, value_b, winner.
    """
    period_a = _normalize_period(period_a)
    period_b = _normalize_period(period_b)
    if period_a is None or period_b is None:
        raise ValueError("Invalid period format. Use YYYY-MM-DD or YYYY-MM-DD - YYYY-MM-DD.")

    def count(period):
        start, end = period
        result = {"callsigns": set(), "contacts": 0, "bands": set()}
        for entry in logbook.entries:
            qso_date = date.fromisoformat(entry["date"].strip())
            if start <= qso_date <= end:
                result["callsigns"].add(entry[key])
                result["contacts"] += 1
                result["bands"].add(entry["band"])
        return result

    value_a = count(period_a)[key]
    value_b = count(period_b)[key]

    if key == "callsigns":
        winner = "A" if len(value_a) > len(value_b) else "B" if len(value_b) > len(value_a) else "TIE"
    elif key == "bands":
        winner = "A" if len(value_a) > len(value_b) else "B" if len(value_b) > len(value_a) else "TIE"
    else:
        winner = "A" if value_a > value_b else "B" if value_b > value_a else "TIE"

    return {
        "period_a": period_a,
        "period_b": period_b,
        "metric": key,
        "value_a": value_a,
        "value_b": value_b,
        "winner": winner,
    }


def summarize_period(logbook, period, keys=("callsigns", "contacts", "bands")):
    """Summarize key metrics for a single period."""
    period = _normalize_period(period)
    if period is None:
        raise ValueError("Invalid period format. Use YYYY-MM-DD or YYYY-MM-DD - YYYY-MM-DD.")
    start, end = period
    summary = {"period": period, "metrics": {}}
    for k in keys:
        summary["metrics"][k] = count_period(logbook, start, end, k)
    return summary


def count_period(logbook, start, end, metric):
    """Count a specific metric within [start, end] inclusive."""
    result = {"callsigns": set(), "contacts": 0, "bands": set()}
    for entry in logbook.entries:
        qso_date = date.fromisoformat(entry["date"].strip())
        if start <= qso_date <= end:
            result["callsigns"].add(entry[metric])
            result["contacts"] += 1
            result["bands"].add(entry["band"])
    return result[metric]


def period_overlap(period_a, period_b):
    """Return True if two periods share any common day."""
    start_a, end_a = _normalize_period(period_a)
    start_b, end_b = _normalize_period(period_b)
    if start_a is None or start_b is None:
        return False
    return not (end_a < start_b or end_b < start_a)


def best_period(logbook, periods, keys=("callsigns", "contacts", "bands")):
    """Return the period that maximizes the sum of all given metrics."""
    best = None
    best_score = -1
    for period in periods:
        score = 0
        for k in keys:
            score += count_period(logbook, *period, k)
        if score > best_score:
            best_score = score
            best = period
    return best, best_score


def format_comparison(result):
    """Return a human-readable comparison string."""
    line1 = "Period A: {} -> {}".format(result["period_a"][0], result["period_a"][1])
    line2 = "Period B: {} -> {}".format(result["period_b"][0], result["period_b"][1])
    line3 = "Metric: {} | A: {} | B: {}".format(
        result["metric"], result["value_a"], result["value_b"]
    )
    line4 = "Winner: {}".format(result["winner"])
    return "\n".join([line1, line2, line3, line4])
