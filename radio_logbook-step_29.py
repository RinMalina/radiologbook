# === Stage 29: Что требует внимания ===
# Project: RadioLogbook
from datetime import datetime, date as dt_date


class AttentionSummary:
    """Builds a 'what needs attention' report from a logbook."""

    def __init__(self, entries):
        self.entries = list(entries)
        self.today = dt_date.today()

    def _parse_date(self, entry):
        value = getattr(entry, "date", None)
        if isinstance(value, dt_date):
            return value
        if value is not None:
            try:
                return datetime.strptime(str(value), "%Y-%m-%d").date()
            except ValueError:
                return None
        return None

    def get_expired(self, grace_days=30):
        expired = []
        for entry in self.entries:
            parsed = self._parse_date(entry)
            if parsed is not None and self.today > parsed + dt_date.fromordinal(grace_days):
                expired.append(entry)
        return expired

    def get_stuck(self, min_days=14):
        stuck = []
        for entry in self.entries:
            parsed = self._parse_date(entry)
            if parsed is None:
                continue
            days_ago = (self.today - parsed).days
            if days_ago >= min_days:
                callsign = getattr(entry, "callsign", None)
                if not callsign or not str(callsign).strip():
                    stuck.append(entry)
        return stuck

    def get_incomplete(self, required_fields=("callsign",)):
        incomplete = []
        for entry in self.entries:
            missing = False
            for field in required_fields:
                value = getattr(entry, field, None)
                if value is None or not str(value).strip():
                    missing = True
                    break
            if missing:
                incomplete.append(entry)
        return incomplete

    def summary(self):
        report = {
            "expired": self.get_expired(),
            "stuck": self.get_stuck(),
            "incomplete": self.get_incomplete(),
        }
        return report

    def __str__(self):
        report = self.summary()
        lines = [
            "Attention summary",
            "=================",
            "Expired:  {}".format(len(report["expired"])),
            "Stuck:    {}".format(len(report["stuck"])),
            "Incomplete: {}".format(len(report["incomplete"])),
        ]
        return "\n".join(lines)
