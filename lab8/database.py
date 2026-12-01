import re
import sqlite3
from pathlib import Path
from typing import Protocol

SEED_FILE = Path(__file__).parent / "data" / "seed.sql"
MAX_ROWS = 20

SCHEMA_DESCRIPTION = """\
departments(department_id, department_name)
teachers(teacher_id, full_name, address, position, email, phone, department_id)
disciplines(discipline_id, discipline_name, hours_count, control_type)
teaching_assignments(assignment_id, teacher_id, discipline_id, classroom_number)
Зв'язки: teachers.department_id -> departments; teaching_assignments пов'язує
teachers і disciplines (N:M)."""

SELECT_RE = re.compile(r"^\s*select\b", re.IGNORECASE)


class QueryError(Exception):
    """The query was rejected or failed."""


class DatabaseGateway(Protocol):
    """Read-only access to the department database."""

    def select(self, sql: str) -> tuple[list[str], list[tuple[object, ...]]]: ...


def validate_select(sql: str) -> str:
    """Allow exactly one SELECT statement, reject everything else."""
    query = sql.strip().rstrip(";").strip()
    if not SELECT_RE.match(query):
        raise QueryError("Only SELECT queries are allowed")
    if ";" in query:
        raise QueryError("Only one statement is allowed")
    return query


class SQLiteGateway:
    """In-memory SQLite database with the data from Lab 4."""

    def __init__(self, seed_file: Path = SEED_FILE) -> None:
        self._conn = sqlite3.connect(":memory:", check_same_thread=False)
        self._conn.executescript(seed_file.read_text(encoding="utf-8"))
        self._conn.execute("PRAGMA query_only = ON")

    def select(self, sql: str) -> tuple[list[str], list[tuple[object, ...]]]:
        query = validate_select(sql)
        try:
            cursor = self._conn.execute(query)
        except sqlite3.Error as exc:
            raise QueryError(str(exc)) from exc
        columns = [d[0] for d in cursor.description or []]
        return columns, cursor.fetchmany(MAX_ROWS)
