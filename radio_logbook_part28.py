# === Stage 28: Взвешенный рейтинг ===
# Project: RadioLogbook
# RadioLogbook - Stage 28: Weighted QSO scoring module
# Standalone module: uses only the standard library.

from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class ScoreConfig:
    """Holds the weights for each scoring component."""

    band_points: float = 1.0
    distance_points: float = 0.0
    operator_points: float = 0.0
    mode_points: float = 0.0

    def total_weight(self) -> float:
        return (
            self.band_points
            + self.distance_points
            + self.operator_points
            + self.mode_points
        )


@dataclass
class QSO:
    """A single radio contact."""

    callsign: str
    band: str
    mode: str = "SSB"
    frequency_mhz: float = 0.0
    rx_power_watts: float = 0.0
    distance_km: float = 0.0
    score: float = 0.0
    score_breakdown: Dict[str, float] = field(default_factory=dict)

    def calculate_score(self, config: ScoreConfig) -> "QSO":
        """Compute the weighted score for this contact."""
        band_table = {
            "160": 1,
            "80": 3,
            "40": 5,
            "20": 7,
            "15": 10,
            "10": 12,
            "6m": 15,
            "2m": 20,
            "70cm": 25,
            "23cm": 30,
        }
        band_value = band_table.get(self.band.upper(), 0)

        max_band = max(band_table.values())
        band_score = band_value * config.band_points

        max_distance = 20000.0
        distance_score = (self.distance_km / max_distance) * 100 * config.distance_points

        max_power = 10000.0
        power_score = min(self.rx_power_watts / max_power, 1.0) * 100 * config.operator_points

        mode_table = {
            "FT8": 5,
            "FT4": 4,
            "SSB": 3,
            "CW": 2,
            "DIGITALE": 3,
            "DATA": 1,
        }
        mode_value = mode_table.get(self.mode.upper(), 1)
        max_mode = max(mode_table.values())
        mode_score = (mode_value / max_mode) * 100 * config.mode_points

        self.score = band_score + distance_score + power_score + mode_score
        self.score_breakdown = {
            "band": band_score,
            "distance": distance_score,
            "operator": power_score,
            "mode": mode_score,
        }
        return self


def leaderboard(qsos: List[QSO], config: ScoreConfig) -> List[QSO]:
    """Return the contacts sorted by score in descending order."""
    return sorted(qsos, key=lambda q: q.score, reverse=True)


def average_score(qsos: List[QSO], config: ScoreConfig) -> float:
    """Return the mean weighted score across all contacts."""
    if not qsos:
        return 0.0
    return sum(q.score for q in qsos) / len(qsos)


def top_call(qsos: List[QSO], config: ScoreConfig) -> QSO:
    """Return the contact with the highest weighted score."""
    if not qsos:
        raise ValueError("Cannot compute top contact for empty list")
    return max(qsos, key=lambda q: q.score)


if __name__ == "__main__":
    demo_config = ScoreConfig(band_points=1.0, distance_points=0.5,
                              operator_points=0.2, mode_points=0.3)

    contacts = [
        QSO("DL1AAA", "20m", "SSB", 14.200, 100.0, 3500.0),
        QSO("DL1BBB", "10m", "FT8", 28.500, 5.0, 18000.0),
        QSO("DL1CCC", "40m", "CW", 7.100, 1000.0, 1200.0),
    ]

    for q in contacts:
        q.calculate_score(demo_config)

    ranked = leaderboard(contacts, demo_config)
    for place, q in enumerate(ranked, start=1):
        print(f"{place}. {q.callsign} -> {q.score:.1f}")

    print(f"Average score: {average_score(contacts, demo_config):.1f}")
    print(f"Top contact: {top_call(contacts, demo_config).callsign}")
