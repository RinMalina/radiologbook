# === Stage 15: История изменений ===
# Project: RadioLogbook
class ContactHistory:
    def __init__(self, changed_at, field, value, note=""):
        self.changed_at = changed_at
        self.field = field
        self.value = value
        self.note = note

    def __repr__(self):
        return (
            f"ContactHistory(changed_at={self.changed_at!r}, "
            f"field={self.field!r}, value={self.value!r}, "
            f"note={self.note!r})"
        )


class QSO:
    def __init__(self, date, band, callsign, report):
        self.history = []
        self._apply("date", date)
        self._apply("band", band)
        self._apply("callsign", callsign)
        self._apply("report", report)

    def _apply(self, field, value):
        self.__dict__[field] = value
        self.history.append(ContactHistory(self._now(), field, value))

    @staticmethod
    def _now():
        import datetime
        return datetime.datetime.now().isoformat(timespec="seconds")

    def update(self, field, value, note=""):
        if field not in ("date", "band", "callsign", "report"):
            raise ValueError(f"Unknown field: {field}")
        old = self.__dict__[field]
        self.__dict__[field] = value
        self.history.append(
            ContactHistory(self._now(), field, value, note=note)
        )

    def get_history(self):
        return list(self.history)

    def __repr__(self):
        return (
            f"QSO(date={self.date!r}, band={self.band!r}, "
            f"callsign={self.callsign!r}, report={self.report!r})"
        )
