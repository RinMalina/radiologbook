# === Stage 57: Тесты импорта и экспорта ===
# Project: RadioLogbook
import csv
import io
import json


def export_logbook_json(logbook):
    data = [
        {
            "date": entry["date"],
            "band": entry["band"],
            "callsign": entry["callsign"],
            "qso": entry["qso"],
        }
        for entry in logbook
    ]
    return json.dumps(data, ensure_ascii=False, indent=2)


def export_logbook_csv(logbook):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["date", "band", "callsign", "qso"])
    for entry in logbook:
        writer.writerow([entry["date"], entry["band"], entry["callsign"], entry["qso"]])
    return output.getvalue()


def import_logbook_json(text):
    data = json.loads(text)
    logbook = []
    for row in data:
        logbook.append(
            {
                "date": row["date"],
                "band": row["band"],
                "callsign": row["callsign"],
                "qso": row["qso"],
            }
        )
    return logbook


def import_logbook_csv(text):
    reader = csv.DictReader(io.StringIO(text))
    logbook = []
    for row in reader:
        logbook.append(
            {
                "date": row["date"],
                "band": row["band"],
                "callsign": row["callsign"],
                "qso": row["qso"],
            }
        )
    return logbook


if __name__ == "__main__":
    sample = [
        {
            "date": "2025-01-15",
            "band": "20m",
            "callsign": "UA1ABC",
            "qso": "59 2000W",
        },
        {
            "date": "2025-01-16",
            "band": "40m",
            "callsign": "UA2XYZ",
            "qso": "57 0800W",
        },
    ]

    json_text = export_logbook_json(sample)
    print(json_text)
    loaded_from_json = import_logbook_json(json_text)
    print(loaded_from_json)

    csv_text = export_logbook_csv(sample)
    print(csv_text)
    loaded_from_csv = import_logbook_csv(csv_text)
    print(loaded_from_csv)

    assert loaded_from_json == sample
    assert loaded_from_csv == sample
    print("All import/export tests passed.")
