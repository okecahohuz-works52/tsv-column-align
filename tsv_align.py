"""Zero-dependency aligned table formatter for TSV and matrix outputs."""
from __future__ import annotations

from typing import Sequence


def format_table(headers: Sequence[str], rows: Sequence[Sequence[object]]) -> str:
    str_headers = [str(h) for h in headers]
    str_rows = [[str(c) for c in r] for r in rows]
    widths = [len(h) for h in str_headers]
    for r in str_rows:
        for i, cell in enumerate(r):
            if i < len(widths):
                widths[i] = max(widths[i], len(cell))
            else:
                widths.append(len(cell))
    fmt_row = lambda cells: " | ".join(cells[i].ljust(widths[i]) if i < len(cells) else " " * widths[i] for i in range(len(widths)))
    sep = "-+-".join("-" * w for w in widths)
    out = [fmt_row(str_headers), sep]
    out.extend(fmt_row(r) for r in str_rows)
    return "\n".join(out)
