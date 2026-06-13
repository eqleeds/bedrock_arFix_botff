import sqlite3
from pathlib import Path

from config.settings import DATABASE_PATH


def get_connection():
    """
    Creates a SQLite connection.
    """

    db_path = Path(DATABASE_PATH)

    if not db_path.parent.exists():
        db_path.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row

    return conn


def initialize_database():
    """
    Creates tables from schema.sql.
    """

    conn = get_connection()

    with open(
        "database/schema.sql",
        "r",
        encoding="utf-8"
    ) as f:

        schema = f.read()

    conn.executescript(schema)

    conn.commit()
    conn.close()
