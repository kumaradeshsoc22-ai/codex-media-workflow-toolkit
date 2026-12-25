"""CSV serialization helpers for downloadable checklists."""
import csv
from io import StringIO
from collections.abc import Iterable, Sequence


def rows_to_csv(headers: Sequence[str], rows: Iterable[Sequence[object]]) -> str:
    """Serialize rows with standard CSV quoting and UTF-8-friendly text."""
    output = StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(headers)
    writer.writerows(rows)
    return output.getvalue()
