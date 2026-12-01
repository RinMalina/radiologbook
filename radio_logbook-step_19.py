# === Stage 19: Месячный отчёт ===
# Project: RadioLogbook
import calendar
from collections import Counter


def month_report(book, month, year, tz=None):
    """Return a monthly report with totals and comparison to the previous month.

    Parameters
    ----------
    book : RadioLogbook
        An in-memory logbook exposing ``callsigns`` (list of Callsign) and
        ``contacts`` (list of Contact).
    month : int
        Month in range 1..12.
    year : int
        Year number.
    tz : tzinfo or None
        Timezone used to interpret contact timestamps.

    Returns
    -------
    dict
        Keys: ``month``, ``year``, ``days``, ``contacts``,
        ``unique_callsigns``, ``top_callsigns``, ``previous_contacts``,
        ``delta_contacts``, ``delta_percentage``.
    """
    from datetime import datetime, timedelta, timezone

    if not 1 <= month <= 12:
        raise ValueError("month must be between 1 and 12")

    days_in_month = calendar.monthrange(year, month)[1]

    def to_local(contact):
        if tz is None:
            return contact.timestamp
        return tz.fromutc(contact.timestamp + timedelta(hours=tz.utcoffset(contact.timestamp)))

    def in_month(ts):
        return (
            ts is not None
            and ts.year == year
            and ts.month == month
            and ts.day <= days_in_month
        )

    local_timestamps = [to_local(c) for c in book.contacts]
    month_contacts = [ts for ts in local_timestamps if in_month(ts)]

    contact_set = Counter(c.callsign.value for c in book.contacts if in_month(c.timestamp, month, year, tz))
    unique_callsigns = len(contact_set)
    top_callsigns = contact_set.most_common(10)

    prev_month = month - 1 if month > 1 else 12
    prev_year = year - 1 if month == 1 else year

    prev_contacts = Counter(
        c.callsign.value
        for c in book.contacts
        if in_month(c.timestamp, prev_month, prev_year, tz)
    )
    previous_contacts = len(prev_contacts)

    delta_contacts = len(month_contacts) - previous_contacts
    delta_percentage = (
        (delta_contacts / previous_contacts * 100) if previous_contacts else 0.0
    )

    return {
        "month": month,
        "year": year,
        "days": days_in_month,
        "contacts": len(month_contacts),
        "unique_callsigns": unique_callsigns,
        "top_callsigns": [
            {"callsign": cs, "count": n} for cs, n in top_callsigns
        ],
        "previous_contacts": previous_contacts,
        "delta_contacts": delta_contacts,
        "delta_percentage": round(delta_percentage, 1),
    }
