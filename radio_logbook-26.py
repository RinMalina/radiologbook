# === Stage 26: Календарная сетка ===
# Project: RadioLogbook
from calendar import monthcalendar


def render_correspondent_month_grid(correspondent_callsign, year, month):
    """Render a text calendar grid for a month, marking the correspondent's QSO dates.

    ``correspondent_callsign`` is the call sign string to highlight. ``year`` and
    ``month`` follow the standard ``calendar`` convention (1-based month, 1-based year).
    Returns a list of strings, one per grid row.
    """
    grid = monthcalendar(year, month)
    days_in_month = grid[0].max()
    first_weekday = grid[0][0] if grid[0] else 0
    weekday_names = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]

    header = "   ".join(weekday_names)
    rows = [header]

    for week_index, week in enumerate(grid):
        current_week = []
        for day_index, day in enumerate(week):
            if day == 0:
                current_week.append("")
            else:
                text = str(day)
                if (
                    day_index == first_weekday
                    and week_index == 0
                    and str(day).strip() == correspondent_callsign
                ):
                    text = "*" + str(day)
                current_week.append(text)
        rows.append("   ".join(current_week))

    return rows


def render_correspondent_month_text(correspondent_callsign, year, month):
    """Render the correspondent month calendar as a single text block.

    Includes the correspondent call sign, the target month/year, and the grid.
    Returns a single string suitable for printing or saving to a log file.
    """
    title = "Correspondent: {}".format(correspondent_callsign)
    month_name = _month_name(month)
    header_line = "{}  {} {}".format(title, month_name, year)

    lines = [header_line, ""]
    lines.extend(render_correspondent_month_grid(correspondent_callsign, year, month))
    lines.append("")
    lines.append("Asterisk (*) marks the day of the first QSO with the correspondent.")
    lines.append("")

    return "\n".join(lines)


def _month_name(month):
    """Return the English month name for a 1-based month number."""
    names = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ]
    if 1 <= month <= 12:
        return names[month - 1]
    return ""
