# === Stage 36: HTML-отчёт ===
# Project: RadioLogbook
def html_escape(value):
    if value is None:
        return ""
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#39;")
    )


def escape_attr(value):
    return html_escape(value).replace("/", "&#47;")


def render_report(logbook):
    lines = []
    lines.append("<!DOCTYPE html>")
    lines.append("<html lang=\"en\">")
    lines.append("<head>")
    lines.append("<meta charset=\"utf-8\">")
    lines.append("<title>RadioLogbook Report</title>")
    lines.append("</head>")
    lines.append("<body>")
    lines.append("<h1>RadioLogbook Report</h1>")
    lines.append("<p>Contacts: %d</p>" % len(logbook))
    lines.append("<table border=\"1\" cellpadding=\"4\" cellspacing=\"0\">")
    lines.append("<thead>")
    lines.append("<tr>")
    lines.append("<th>Date</th>")
    lines.append("<th>Band</th>")
    lines.append("<th>Call Sign</th>")
    lines.append("<th>QSO Report</th>")
    lines.append("</tr>")
    lines.append("</thead>")
    lines.append("<tbody>")
    for contact in sorted(logbook, key=lambda c: c.date):
        lines.append("<tr>")
        lines.append("<td>%s</td>" % escape_attr(contact.date))
        lines.append("<td>%s</td>" % escape_attr(contact.band))
        lines.append("<td>%s</td>" % escape_attr(contact.callsign))
        lines.append("<td>%s</td>" % escape_attr(contact.report))
        lines.append("</tr>")
    lines.append("</tbody>")
    lines.append("</table>")
    lines.append("</body>")
    lines.append("</html>")
    return "\n".join(lines)
