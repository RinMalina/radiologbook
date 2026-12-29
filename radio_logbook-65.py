# === Stage 65: Демонстрационный сценарий ===
# Project: RadioLogbook
def demo(db):
    print("=== RadioLogbook Demo ===")
    call = "DL1ABC"
    band = "20m"
    mode = "SSB"
    report = "599"

    link = db.make_link(date="2025-01-15", band=band, mode=mode, call=call, report=report)
    db.save_link(link)

    print(f"Saved: {link}")

    if db.find_link(date="2025-01-15", band=band, call=call):
        print(f"Confirmed: {call} on {band}")
    else:
        print(f"Missing: {call}")

    db.log("demo: created a sample link")
    db.save_log()

    for entry in db.get_links():
        print(entry)
