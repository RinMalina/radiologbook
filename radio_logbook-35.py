# === Stage 35: Отчёт в Markdown ===
# Project: RadioLogbook
def export_markdown_report(connections, columns):
    """
    Build a Markdown report from logbook connections.

    connections: list of dicts with fields given by 'columns'.
    columns:     list of field names in display order.
    Returns:     a Markdown string with a table and a title row.
    """
    header = "| " + " | ".join(columns) + " |\n"
    separator = "| " + " | ".join(["---"] * len(columns)) + " |\n"
    rows = []
    for conn in connections:
        cells = [str(conn.get(column, "")) for column in columns]
        rows.append("| " + " | ".join(cells) + " |")
    body = header + separator + "\n".join(rows)
    return "# Radio Logbook\n\n" + body
