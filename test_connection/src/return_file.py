import csv
import json
from pathlib import Path


def _to_cell_value(value):
    if value is None:
        return ""
    if isinstance(value, (dict, list, tuple)):
        return json.dumps(value, ensure_ascii=False)
    return value


def list_to_csv(
    rows: list[dict],
    output_path: str,
    columns: list[str] | None = None,
    delimiter: str = ";",
    encoding: str = "utf-8-sig",
) -> Path:

    if columns is None:
        columns = list(dict.fromkeys(k for row in rows for k in row))

    output = Path(output_path)
    with output.open("w", newline="", encoding=encoding) as f:
        writer = csv.writer(f, delimiter=delimiter)
        if columns:
            writer.writerow(columns)
            for row in rows:
                writer.writerow([_to_cell_value(row.get(col)) for col in columns])

    return output
