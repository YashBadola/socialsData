import sqlite3
import json
from pathlib import Path
import datetime

class DatabaseBuilder:
    def __init__(self, personality_dir):
        self.personality_dir = Path(personality_dir)
        self.processed_dir = self.personality_dir / "processed"
        self.data_file = self.processed_dir / "data.jsonl"
        self.db_file = self.processed_dir / "database.db"

    def build(self):
        """
        Builds a SQLite database from the processed data.jsonl file.
        """
        if not self.data_file.exists():
            raise FileNotFoundError(f"Data file not found at {self.data_file}")

        # Connect to DB (create if not exists)
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()

        # Create schema
        self._create_schema(cursor)

        # Process data
        self._populate_data(cursor)

        conn.commit()
        conn.close()
        print(f"Database successfully built at {self.db_file}")

    def _create_schema(self, cursor):
        """Creates the database schema."""
        cursor.execute("DROP TABLE IF EXISTS excerpts")
        cursor.execute("DROP TABLE IF EXISTS works")

        cursor.execute("""
            CREATE TABLE works (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                source_filename TEXT UNIQUE,
                processed_at TIMESTAMP
            )
        """)

        cursor.execute("""
            CREATE TABLE excerpts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                work_id INTEGER,
                text TEXT,
                length INTEGER,
                FOREIGN KEY (work_id) REFERENCES works (id)
            )
        """)

    def _populate_data(self, cursor):
        """Reads jsonl and populates the tables."""

        # Track inserted works to get their IDs
        # Key: source_filename, Value: work_id
        works_map = {}

        with open(self.data_file, 'r', encoding='utf-8') as f:
            for line in f:
                try:
                    record = json.loads(line)
                    text = record.get("text", "")
                    source = record.get("source", "unknown")

                    if not text:
                        continue

                    # Insert work if not exists
                    if source not in works_map:
                        # Try to derive a title from the filename
                        title = source.replace(".txt", "").replace("_", " ").title()

                        cursor.execute(
                            "INSERT INTO works (title, source_filename, processed_at) VALUES (?, ?, ?)",
                            (title, source, datetime.datetime.now())
                        )
                        works_map[source] = cursor.lastrowid

                    work_id = works_map[source]

                    # Insert excerpt
                    cursor.execute(
                        "INSERT INTO excerpts (work_id, text, length) VALUES (?, ?, ?)",
                        (work_id, text, len(text))
                    )

                except json.JSONDecodeError:
                    print(f"Skipping invalid JSON line: {line[:50]}...")
