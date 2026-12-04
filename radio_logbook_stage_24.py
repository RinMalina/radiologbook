# === Stage 24: Прогноз сроков ===
# Project: RadioLogbook
from datetime import date, timedelta


def predict_next_occurrences(call_sign, intervals, count):
    """
    Predict the next `count` dates a QSO with `call_sign` might occur,
    based on the gaps between previously logged QSOs.

    Args:
        call_sign (str): The call sign whose activity we forecast.
        intervals (list[int]): Ordered list of day-gaps between past QSOs.
                               Smallest gaps are weighted as most frequent.
        count (int): Number of upcoming dates to predict.

    Returns:
        list[date]: The next `count` predicted dates, sorted ascending.
    """
    if not intervals:
        raise ValueError("No previous intervals to predict from")

    interval_days = _most_common_intervals(intervals, count)
    if not interval_days:
        raise ValueError("Not enough intervals to build a forecast")

    last_qso = _last_activity_date(call_sign, intervals)
    if last_qso is None:
        raise ValueError("No activity found for call sign")

    predictions = []
    cursor = last_qso + timedelta(days=interval_days[0])
    while len(predictions) < count:
        if cursor not in predictions:
            predictions.append(cursor)
        cursor += timedelta(days=interval_days[1] if len(interval_days) > 1 else interval_days[0])
    return predictions


def _most_common_intervals(intervals, count):
    """Return the `count` most frequent intervals, smallest first."""
    frequency = {}
    for gap in intervals:
        frequency[gap] = frequency.get(gap, 0) + 1
    ordered = sorted(frequency, key=lambda g: (-frequency[g], g))
    return ordered[:count]


def _last_activity_date(call_sign, intervals):
    """
    Infer the last logged QSO date from the intervals list.

    The intervals represent day-gaps between consecutive QSOs. We anchor
    the sequence to a reference date (the last day we have activity) and
    walk backwards using the intervals.
    """
    reference = date.today()
    ordered = sorted(intervals)
    current = reference
    for gap in reversed(ordered):
        current -= timedelta(days=gap)
    return current


def forecast_schedule(call_sign, intervals, count=7):
    """
    Build a human-friendly forecast line for a QSO.

    Example output:
        "Next QSOs likely on: 2025-01-10, 2025-01-14, 2025-01-18"
    """
    predictions = predict_next_occurrences(call_sign, intervals, count)
    formatted = [p.isoformat() for p in predictions]
    return "Next QSOs likely on: " + ", ".join(formatted)
