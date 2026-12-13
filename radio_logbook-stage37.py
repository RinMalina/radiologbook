# === Stage 37: Карточка записи ===
# Project: RadioLogbook
CARD_WIDTH = 36


def build_record_card(record):
    lines = []
    date = record.get("date", "?")
    band = record.get("band", "?")
    callsign = record.get("callsign", "?")
    report = record.get("report", "?")
    lines.append(f"  {date}  {band}  {callsign}  {report}")
    lines.append(f"  {'-' * CARD_WIDTH}")
    for correspondent in record.get("correspondents", []):
        lines.extend(_build_correspondent_line(correspondent))
    return lines


def _build_correspondent_line(correspondent):
    lines = []
    cq = correspondent.get("cq", "")
    itu = correspondent.get("itu", "")
    region = correspondent.get("region", "")
    prefix = f"  {'  '.join(filter(None, [cq, itu, region]))}"
    lines.append(prefix)
    if correspondent.get("gridsquare"):
        lines.append(f"      gs: {correspondent['gridsquare']}")
    if correspondent.get("first_contact"):
        lines.append(f"      first: {correspondent['first_contact']}")
    if correspondent.get("notes"):
        lines.append(f"      notes: {correspondent['notes']}")
    return lines


def render_record_card(record):
    lines = build_record_card(record)
    return "\n".join(lines)
