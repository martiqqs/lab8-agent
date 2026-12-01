from lab8.database import DatabaseGateway, QueryError


def format_rows(columns: list[str], rows: list[tuple[object, ...]]) -> str:
    if not rows:
        return "Запит виконано, рядків не знайдено."
    lines = [" | ".join(columns)]
    lines += [" | ".join(str(v) for v in row) for row in rows]
    return "\n".join(lines)


def run_department_query(gateway: DatabaseGateway, sql: str) -> str:
    """Execute an LLM-generated SELECT and return rows as text."""
    try:
        columns, rows = gateway.select(sql)
    except QueryError as exc:
        return f"Помилка: {exc}"
    return format_rows(columns, rows)
