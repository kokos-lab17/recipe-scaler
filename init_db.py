import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

database = BASE_DIR / "recipe_scaler.db"
schema = BASE_DIR / "schema.sql"

with sqlite3.connect(database) as connection:
    connection.executescript(
        schema.read_text(encoding="utf-8")
    )

print("Database initialized successfully!")