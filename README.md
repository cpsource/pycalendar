# pycalendar

Generate a printable, single-month PDF calendar.

`pycalendar.py` builds a landscape PDF for any month and year. The page has a
`MONTH Year` title, weekday sub-headers (Sunday through Saturday), and a grid of
boxes — one per day — with the day-of-month number printed in the upper-right
corner of each box.

## Requirements

- Python 3
- [reportlab](https://pypi.org/project/reportlab/)

Install the dependency:

```bash
pip install reportlab
```

## Usage

```bash
python3 pycalendar.py MONTH YEAR
```

- `MONTH` — a number (`1`–`12`) or a name (`August`, `aug`).
- `YEAR` — a four-digit year (e.g. `2026`).

The script writes a file named `MONTH_YEAR.pdf` in the current directory and
prints the filename it created.

### Examples

```bash
python3 pycalendar.py 8 2026          # -> August_2026.pdf
python3 pycalendar.py August 2026     # -> August_2026.pdf
python3 pycalendar.py aug 2026        # -> August_2026.pdf
```

## Output

- **Page size:** US Letter, landscape orientation.
- **Layout:** seven columns (Sunday–Saturday); rows expand to fit the number of
  weeks in the month. Days that fall outside the month are left blank.

## Printing

Open the PDF and print with **Landscape** orientation and **Letter** paper.
If your PDF viewer clips the grid, set scaling to *Fit to page*. Browser PDF
extensions can mishandle the print dialog — downloading the file and printing
from a desktop PDF viewer (or your OS print dialog) is the most reliable.
