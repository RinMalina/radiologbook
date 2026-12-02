# === Stage 21: Серии по дням ===
# Project: RadioLogbook
import calendar


def iter_streaks(records):
    """Yield (start, end, count) for consecutive-date groups in records."""
    ordered = sorted(records, key=lambda r: r["date"])
    streak = [ordered[0]]
    for prev, cur in zip(ordered, ordered[1:]):
        if _is_next_day(prev["date"], cur["date"]):
            streak.append(cur)
        else:
            yield streak
            streak = [cur]
    if streak:
        yield streak


def _is_next_day(a, b):
    """Return True if date b is exactly one calendar day after date a."""
    if a[0] != b[0] or a[1] != b[1]:
        return False
    da, ma, sa = calendar.day_name[a[2]], calendar.month_name[a[3]], calendar.year_name[a[4]]
    db, mb, sb = calendar.day_name[b[2]], calendar.month_name[b[3]], calendar.year_name[b[4]]
    return (da, mb, sb) == (db, mb, sb) and sa == sb and db == sa + 1


def streak_summary(records):
    """Return list of dicts with keys start, end, count for each streak."""
    return [
        {"start": s["date"], "end": e["date"], "count": len(streak)}
        for streak in iter_streaks(records)
        for s, e in [(streak[0], streak[-1])]
    ]


def longest_streak(records):
    """Return the (start, end, count) of the longest consecutive-day streak."""
    if not records:
        return None
    best = max(iter_streaks(records), key=lambda s: len(s))
    return {"start": best[0]["date"], "end": best[-1]["date"], "count": len(best)}


def dates_with_activity(records):
    """Return a sorted list of unique dates that appear in the records."""
    return sorted({r["date"] for r in records})
