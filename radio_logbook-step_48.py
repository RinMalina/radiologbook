# === Stage 48: Справка по командам ===
# Project: RadioLogbook
HELP_TEXT = """
RadioLogbook - Help
Commands:
  add    Add a new QSO.
  list   List QSOs.
  get    Show a single QSO by date and callsign.
  remove Delete a QSO by date and callsign.
  search Filter QSOs by band or callsign.
  stats  Show statistics.
  help   Show this help.
Band examples: 160m, 40m, 20m, 15m, 10m, 6m, 2m, 70m.
Modes examples: CW, SSB, FT8, FT4, PSK, RTTY, DIGI.
Example: add 2024-05-01 14m SSB DL1ABC Good 599/599
"""


def format_help():
    return HELP_TEXT


def parse_qso(date_str, band_str, mode_str, callsign, report):
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid date. Use format YYYY-MM-DD.")
    if band_str not in ("160m", "80m", "40m", "20m", "15m", "10m", "6m", "2m", "70m"):
        raise ValueError("Invalid band. Use one of: 160m 80m 40m 20m 15m 10m 6m 2m 70m.")
    return {"date": date_str, "band": band_str, "mode": mode_str,
            "callsign": callsign, "report": report}


def search_qsos(qsos, band=None, callsign=None):
    result = []
    for qso in qsos:
        if band and qso["band"] != band:
            continue
        if callsign and callsign not in qso["callsign"]:
            continue
        result.append(qso)
    return result


def show_stats(qsos):
    bands = {}
    for qso in qsos:
        bands[qso["band"]] = bands.get(qso["band"], 0) + 1
    total = len(qsos)
    print("Total QSOs: %d" % total)
    for band in sorted(bands, key=lambda b: bands[b], reverse=True):
        print("  %s: %d" % (band, bands[band]))
