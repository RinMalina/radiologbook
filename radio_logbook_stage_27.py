# === Stage 27: Ключевые метрики ===
# Project: RadioLogbook
from collections import Counter

def compute_project_metrics(connections):
    """Return a dict with key statistics derived from the connection records."""
    if not connections:
        return {"total_connections": 0, "unique_operators": 0,
                "unique_call_signs": 0, "most_active_operator": None}

    total = len(connections)
    operators = {c["operator"] for c in connections}
    call_signs = {c["call_sign"] for c in connections}

    operator_counts = Counter(c["operator"] for c in connections)
    most_active = operator_counts.most_common(1)[0][0]

    return {
        "total_connections": total,
        "unique_operators": len(operators),
        "unique_call_signs": len(call_signs),
        "most_active_operator": most_active,
        "most_active_operator_count": operator_counts.most_common(1)[0][1],
    }


def format_metrics_report(metrics):
    """Return a neatly aligned multi-line text report for the metrics dict."""
    lines = []
    lines.append("=" * 40)
    lines.append("        RADIOLOGBOOK PROJECT REPORT")
    lines.append("=" * 40)
    lines.append(f"Total connections:        {metrics['total_connections']}")
    lines.append(f"Unique operators:         {metrics['unique_operators']}")
    lines.append(f"Unique call signs:        {metrics['unique_call_signs']}")
    lines.append(f"Most active operator:     {metrics['most_active_operator']}")
    lines.append(f"Most active connections:  {metrics['most_active_operator_count']}")
    lines.append("-" * 40)
    return "\n".join(lines)


def print_metrics_report(metrics):
    """Print the metrics report to standard output."""
    print(format_metrics_report(metrics))


def main():
    sample = [
        {"date": "2024-05-01", "band": "20m", "operator": "AL123", "call_sign": "DL1ABC"},
        {"date": "2024-05-02", "band": "40m", "operator": "AL123", "call_sign": "DL1XYZ"},
        {"date": "2024-05-03", "band": "15m", "operator": "AL123", "call_sign": "DL1QRS"},
        {"date": "2024-05-04", "band": "20m", "operator": "AL456", "call_sign": "DL2DEF"},
        {"date": "2024-05-05", "band": "80m", "operator": "AL789", "call_sign": "DL1ABC"},
    ]
    metrics = compute_project_metrics(sample)
    print_metrics_report(metrics)


if __name__ == "__main__":
    main()
