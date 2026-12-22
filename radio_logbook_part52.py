# === Stage 52: Напоминания ===
# Project: RadioLogbook
class Reminder:
    def __init__(self, due_date, message=""):
        self.due_date = due_date
        self.message = message or "Reminder"

    def is_overdue(self, today=None):
        today = today or _today()
        return today > self.due_date

    def __repr__(self):
        status = "OVERDUE" if self.is_overdue() else "pending"
        return f"Reminder({self.due_date}, {status})"


def _today():
    return datetime.now().date()


class ReminderBook:
    def __init__(self):
        self._reminders = {}

    def add(self, due_date, message="", qso_id=None):
        reminder = Reminder(due_date, message)
        if qso_id is not None:
            reminder.qso_id = qso_id
        self._reminders[qso_id] = reminder
        return reminder

    def remove(self, qso_id):
        return self._reminders.pop(qso_id, None)

    def get(self, qso_id):
        return self._reminders.get(qso_id)

    def due(self, today=None):
        today = today or _today()
        return [r for r in self._reminders.values() if not r.is_overdue(today)]

    def overdue(self, today=None):
        today = today or _today()
        return [r for r in self._reminders.values() if r.is_overdue(today)]

    def count_overdue(self, today=None):
        return len(self.overdue(today))

    def __len__(self):
        return len(self._reminders)
