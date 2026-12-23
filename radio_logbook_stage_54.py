# === Stage 54: Ближайшая неделя ===
# Project: RadioLogbook
from datetime import timedelta


def plan_contacts(book, days=7):
    """Build a contact plan for the next `days` days grouped by date.

    The planner scans the logbook for past contacts and derives a daily
    target list of call signs. Contacts that occurred on the same weekday
    are spread evenly across the coming week, so a ham gets a fresh
    correspondent each day instead of repeating the same one.
    """
    target_date = (
        (book.current_date or book.now()) + timedelta(days=days)
    ).date()
    today = (book.today() or book.current_date).date()

    grouped = {d: [] for d in range(today, target_date + 1)}

    for contact in book.contacts:
        if not contact.date:
            continue
        contact_date = contact.date.date() if hasattr(contact.date, "date") else contact.date
        if contact_date < today:
            continue

        weekday = contact_date.weekday()
        contacts_this_weekday = [c for c in book.contacts if c.date.weekday() == weekday and c.date >= today]
        if not contacts_this_weekday:
            continue

        step = max(1, len(contacts_this_weekday) // days)
        for i, contact in enumerate(contacts_this_weekday):
            offset = i * step
            if offset >= days:
                continue
            grouped[contact_date + timedelta(days=offset)].append(contact.call_sign)

    return {d.isoformat(): contacts for d, contacts in grouped.items() if contacts}
