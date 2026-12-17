# === Stage 46: Режим dry-run ===
# Project: RadioLogbook
def render_changes(changes):
    if not changes:
        return "No changes were made."
    lines = ["The following changes would be applied:"]
    for change in changes:
        lines.append("  - " + change)
    return "\n".join(lines)


def build_changes(args, operation, record):
    changes = []
    if args.dry_run:
        changes.append("Dry-run mode: no changes will be saved.")
    if operation == "add":
        if record.get("cqdx") is not None:
            changes.append("Add new correspondence record with callsign " + str(record.get("cqdx")))
            changes.append("  date: " + str(record.get("date")))
            changes.append("  band: " + str(record.get("band")))
            changes.append("  report: " + str(record.get("report")))
    elif operation == "update":
        changes.append("Update existing correspondence record.")
        if record.get("date") is not None:
            changes.append("  date: " + str(record.get("date")))
        if record.get("band") is not None:
            changes.append("  band: " + str(record.get("band")))
        if record.get("report") is not None:
            changes.append("  report: " + str(record.get("report")))
    elif operation == "delete":
        changes.append("Delete correspondence record with callsign " + str(record.get("cqdx")))
    return changes
