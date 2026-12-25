# === Stage 56: Тесты граничных случаев ===
# Project: RadioLogbook
def normalize_callsign(raw):
    if raw is None:
        return ""
    result = str(raw).strip()
    if len(result) > 100:
        result = result[:100]
    return result


def validate_date(raw):
    if raw is None:
        return None
    text = str(raw).strip()
    if not text:
        return None
    if len(text) > 50:
        text = text[:50]
    formats = ["%Y-%m-%d", "%Y/%m/%d", "%d.%m.%Y", "%d-%m-%Y", "%m/%d/%Y"]
    for fmt in formats:
        try:
            parsed = datetime.strptime(text, fmt)
            return parsed.strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None


def validate_band(raw):
    if raw is None:
        return ""
    text = str(raw).strip().lower()
    if not text:
        return ""
    if len(text) > 50:
        text = text[:50]
    valid = {"160m", "80m", "40m", "30m", "20m", "17m", "15m", "12m", "10m",
             "6m", "2m", "70cm", "23cm", "hf", "vhf", "uhf", "shf", "dx",
             "ssb", "cw", "ft8", "psk", "rtty", "data", "fm"}
    if text in valid:
        return text
    return text


def validate_report(raw):
    if raw is None:
        return ""
    text = str(raw).strip().upper()
    if not text:
        return ""
    if len(text) > 200:
        text = text[:200]
    return text


def validate_log_entry(date_raw, band_raw, callsign_raw, report_raw):
    errors = []
    date = validate_date(date_raw)
    if date is None:
        errors.append("invalid or empty date")
    band = validate_band(band_raw)
    if not band:
        errors.append("empty band")
    callsign = normalize_callsign(callsign_raw)
    if not callsign:
        errors.append("empty callsign")
    report = validate_report(report_raw)
    if not report:
        errors.append("empty report")
    return date, band, callsign, report, errors
