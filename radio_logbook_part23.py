# === Stage 23: Связи по диапазонам ===
# Project: RadioLogbook
from collections import Counter


def count_by_band(mode, connections):
    """Return a Counter of bands for a given modulation mode.

    mode is one of the supported band keys, e.g. 'HF' or 'VHF'.
    """
    return Counter(
        c.band for c in connections if c.mode == mode and c.band in BANDS
    )


def count_by_mode(bands, connections):
    """Return a Counter of modulation modes for a given band.

    bands is a band key such as 'HF' or 'VHF'.
    """
    return Counter(
        c.mode for c in connections if c.band == bands and c.mode in MODES
    )


def count_by_band_and_mode(bands, modes, connections):
    """Return a nested Counter: bands -> mode -> count.

    Restricts the report to the requested bands and modes.
    """
    result = Counter()
    for band in bands:
        for mode in modes:
            result[band] = Counter(
                c.mode
                for c in connections
                if c.band == band and c.mode == mode
            )
    return result


def top_bands(by_band, top=10):
    """Return the most common bands from a band Counter."""
    return by_band.most_common(top)


def top_modes(by_mode, top=10):
    """Return the most common modes from a mode Counter."""
    return by_mode.most_common(top)


BANDS = ('HF', 'VHF', 'UHF')
MODES = ('SSB', 'CW', 'FT8', 'PSK', 'FM', 'RTTY')


if __name__ == '__main__':
    _SAMPLE = [
        {'band': 'HF', 'mode': 'FT8'},
        {'band': 'HF', 'mode': 'FT8'},
        {'band': 'HF', 'mode': 'SSB'},
        {'band': 'VHF', 'mode': 'FM'},
        {'band': 'VHF', 'mode': 'FM'},
        {'band': 'UHF', 'mode': 'SSB'},
    ]
    print(count_by_band('HF', _SAMPLE))
    print(count_by_mode('VHF', _SAMPLE))
    print(count_by_band_and_mode(('HF', 'VHF'), ('SSB', 'FT8'), _SAMPLE))
