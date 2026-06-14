#!/usr/bin/env python3
"""pycalendar.py - build a one-month PDF calendar.

Usage:
    python3 pycalendar.py MONTH YEAR

MONTH may be a number (1-12) or a name ("June", "jun").
Produces a landscape PDF named like "June_2026.pdf" containing a grid of
boxes for each day, a "MONTH Year" title, weekday sub-headers
(Sunday..Saturday), and the day-of-month number in the upper-right corner
of each box.
"""

import calendar
import sys

from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas

WEEKDAYS = ["Sunday", "Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday"]


def parse_month(value):
    """Return a month number 1-12 from a number or a (partial) name."""
    try:
        month = int(value)
        if 1 <= month <= 12:
            return month
        raise ValueError
    except ValueError:
        name = value.strip().lower()
        for i in range(1, 13):
            full = calendar.month_name[i].lower()
            abbr = calendar.month_abbr[i].lower()
            if name in (full, abbr) or full.startswith(name):
                return i
    raise SystemExit("Invalid month: %r (use 1-12 or a month name)" % value)


def build_calendar(month, year):
    """Write the PDF for the given month/year and return its filename."""
    filename = "%s_%d.pdf" % (calendar.month_name[month], year)

    page_width, page_height = landscape(letter)
    c = canvas.Canvas(filename, pagesize=(page_width, page_height))

    margin = 0.5 * inch

    # Title: "MONTH Year"
    title = "%s %d" % (calendar.month_name[month], year)
    title_height = 0.5 * inch
    title_y = page_height - margin - title_height
    c.setFont("Helvetica-Bold", 28)
    c.drawCentredString(page_width / 2.0, title_y + 0.1 * inch, title)

    # Geometry of the grid.
    grid_left = margin
    grid_right = page_width - margin
    grid_width = grid_right - grid_left
    col_width = grid_width / 7.0

    header_height = 0.3 * inch
    grid_top = title_y - 0.15 * inch
    grid_bottom = margin

    # Sunday-first weeks for this month.
    cal = calendar.Calendar(firstweekday=6)  # 6 == Sunday
    weeks = cal.monthdayscalendar(year, month)
    num_weeks = len(weeks)

    header_bottom = grid_top - header_height
    row_height = (header_bottom - grid_bottom) / num_weeks

    # Weekday sub-headers.
    c.setFont("Helvetica-Bold", 12)
    for col, day_name in enumerate(WEEKDAYS):
        x_center = grid_left + col * col_width + col_width / 2.0
        c.drawCentredString(x_center, header_bottom + 0.09 * inch, day_name)

    # Vertical lines (8 lines for 7 columns).
    c.setLineWidth(1)
    for col in range(8):
        x = grid_left + col * col_width
        c.line(x, grid_bottom, x, grid_top)

    # Horizontal lines: top, below header, and below each week row.
    c.line(grid_left, grid_top, grid_right, grid_top)
    c.line(grid_left, header_bottom, grid_right, header_bottom)
    for row in range(num_weeks + 1):
        y = header_bottom - row * row_height
        c.line(grid_left, y, grid_right, y)

    # Day numbers in the upper-right corner of each box.
    c.setFont("Helvetica", 14)
    pad = 0.08 * inch
    for row, week in enumerate(weeks):
        for col, day in enumerate(week):
            if day == 0:
                continue
            box_right = grid_left + (col + 1) * col_width
            box_top = header_bottom - row * row_height
            c.drawRightString(box_right - pad, box_top - pad - 0.14 * inch,
                              str(day))

    c.showPage()
    c.save()
    return filename


def main(argv):
    if len(argv) != 3:
        raise SystemExit("Usage: python3 pycalendar.py MONTH YEAR")
    month = parse_month(argv[1])
    try:
        year = int(argv[2])
    except ValueError:
        raise SystemExit("Invalid year: %r" % argv[2])
    filename = build_calendar(month, year)
    print("Wrote %s" % filename)


if __name__ == "__main__":
    main(sys.argv)
