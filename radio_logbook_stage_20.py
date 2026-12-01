# === Stage 20: Аномальные значения ===
# Project: RadioLogbook
from statistics import median, mean, stdev


def detect_outliers(records, field, k=2.0):
    """Flag records whose numeric field is anomalous using a simple
    z-score based statistical method. A record is considered an outlier
    when its value deviates from the mean by more than k standard
    deviations."""
    values = [record[field] for record in records if record.get(field) is not None]
    if len(values) < 2:
        return []
    data_mean = mean(values)
    data_std = stdev(values)
    if data_std == 0:
        return []
    anomalies = []
    for record in records:
        value = record.get(field)
        if value is not None:
            z = abs(value - data_mean) / data_std
            if z > k:
                anomalies.append((record, z, value))
    anomalies.sort(key=lambda item: item[1], reverse=True)
    return anomalies


def summarize_statistics(records, field):
    """Compute basic descriptive statistics for a numeric field."""
    values = [record[field] for record in records if record.get(field) is not None]
    if not values:
        return {"count": 0, "mean": None, "median": None, "std": None}
    return {
        "count": len(values),
        "mean": mean(values),
        "median": median(values),
        "std": stdev(values) if len(values) > 1 else 0.0,
    }
