import csv
import io
from datetime import datetime
from fastapi.responses import Response


def _safe(value):
    """Защита от CSV-инъекций: значения, начинающиеся с = + - @, экранируем апострофом."""
    if isinstance(value, str) and value[:1] in ("=", "+", "-", "@"):
        return "'" + value
    return value


def csv_response(filename: str, header: list, rows: list) -> Response:
    """CSV в utf-8-sig (BOM), чтобы Excel сразу читал кириллицу; разделитель — ';'."""
    buf = io.StringIO()
    writer = csv.writer(buf, delimiter=";")
    writer.writerow(header)
    for row in rows:
        writer.writerow([_safe(v) for v in row])
    return Response(
        content="\ufeff" + buf.getvalue(),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{filename}-{datetime.now():%Y-%m-%d}.csv"'},
    )
