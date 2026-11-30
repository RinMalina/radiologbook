# === Stage 16: Просмотр истории ===
# Project: RadioLogbook
"""RadioLogbook - Stage 16: compact history view of a single QSO record.

Standalone module that renders one QSO (contact) as a compact, readable
text block. Uses only the Python standard library.
"""

from datetime import date


class QSO:
    """A single radio contact between two stations."""

    def __init__(self, date, band, callsign, report):
        self.date = date
        self.band = band
        self.callsign = callsign
        self.report = report

    def to_compact(self):
        """Return a compact one-line history view of this QSO."""
        return (
            f"{self.date} {self.band} {self.callsign} {self.report}"
        )


def print_qso_history(qso):
    """Print the compact history of a QSO record."""
    line = qso.to_compact()
    print(line)
    return line


def format_qso_history(qso):
    """Return the compact history of a QSO record as a string."""
    return qso.to_compact()


if __name__ == "__main__":
    sample = QSO(date=date(2024, 5, 17), band="20m", callsign="DL1ABC", report="59")
    print_qso_history(sample)
