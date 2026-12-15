# === Stage 42: Повторные связи ===
# Project: RadioLogbook
def find_duplicate_contacts(records, days=1):
    """Return a list of duplicate contacts (same correspondent within the given number of days)."""
    from datetime import datetime, timedelta

    result = []
    for record in records:
        contact_date = datetime.strptime(record["date"], "%Y-%m-%d")
        for other in records:
            if other is record:
                continue
            other_date = datetime.strptime(other["date"], "%Y-%m-%d")
            if other["call_sign"] == record["call_sign"]:
                if abs((contact_date - other_date).days) <= days:
                    result.append(other)
    return result
