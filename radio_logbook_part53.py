# === Stage 53: Повторяющиеся напоминания ===
# Project: RadioLogbook
"""RadioLogbook.recurring_reminders - repeating reminder scheduling.

Supports daily, weekly, and monthly recurrence for reminders.
Computes the next occurrence date from a given start date.
"""

from datetime import date, timedelta


class RecurringReminder:
    """A reminder that repeats on a fixed interval.

    Attributes:
        text: reminder message.
        interval: one of "daily", "weekly", "monthly".
        start: date of the first occurrence.
        weekday: preferred weekday for weekly reminders (0=Monday..6=Sunday).
    """

    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"

    def __init__(self, text, interval, start, weekday=None):
        if interval not in (self.DAILY, self.WEEKLY, self.MONTHLY):
            raise ValueError("interval must be 'daily', 'weekly' or 'monthly'")
        self.text = text
        self.interval = interval
        self.start = start
        self.weekday = weekday

    def next_occurrence(self, from_date):
        """Return the next occurrence date strictly after from_date.

        For monthly recurrence the day is clamped to the last valid day of the
        resulting month so that dates like the 31st remain valid.
        """
        current = self.start
        while current <= from_date:
            current = self._advance(current)
        return current

    def _advance(self, current):
        if self.interval == self.DAILY:
            return current + timedelta(days=1)
        if self.interval == self.WEEKLY:
            if self.weekday is None:
                return current + timedelta(weeks=1)
            step = (self.weekday - current.weekday()) % 7
            return current + timedelta(weeks=1) + timedelta(days=step)
        return self._last_day_of_month(current.month, current.year)

    @staticmethod
    def _last_day_of_month(month, year):
        days_in_month = [31, 29 if year % 4 and not year % 100 else 28
                         if year % 400 else 28 if year % 100 else 29, 31,
                         30, 31, 30, 31, 31, 30, 31, 30, 31]
        last = days_in_month[month - 1]
        return date(year, month, last)

    def upcoming(self, days_ahead=7):
        """Return the next occurrence date within days_ahead days."""
        nxt = self.next_occurrence(date.today())
        while (nxt - date.today()).days > days_ahead:
            nxt = self._advance(nxt)
        return nxt
