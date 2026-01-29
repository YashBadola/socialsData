import sqlite3
import json
from pathlib import Path

class DatabaseManager:
    def __init__(self, db_path="socials.db"):
        self.db_path = db_path
        self.conn = None

    def connect(self):
        if self.conn is None:
            self.conn = sqlite3.connect(self.db_path)
            self.conn.row_factory = sqlite3.Row

    def close(self):
        if self.conn:
            self.conn.close()
            self.conn = None

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

    def init_db(self):
        with self:
            cursor = self.conn.cursor()

            # Personalities table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS personalities (
                    id TEXT PRIMARY KEY,
                    name TEXT,
                    description TEXT,
                    system_prompt TEXT,
                    sources TEXT -- JSON string
                )
            """)

            # Chunks table (Processed text data)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chunks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    personality_id TEXT,
                    source TEXT,
                    content TEXT,
                    FOREIGN KEY(personality_id) REFERENCES personalities(id)
                )
            """)

            # QA Pairs table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS qa_pairs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    personality_id TEXT,
                    source TEXT,
                    instruction TEXT,
                    response TEXT,
                    FOREIGN KEY(personality_id) REFERENCES personalities(id)
                )
            """)

            self.conn.commit()

    def add_personality(self, p_id, name, description, system_prompt, sources):
        opened_here = False
        if self.conn is None:
            self.connect()
            opened_here = True

        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                INSERT OR REPLACE INTO personalities (id, name, description, system_prompt, sources)
                VALUES (?, ?, ?, ?, ?)
            """, (p_id, name, description, system_prompt, json.dumps(sources)))
            self.conn.commit()
        finally:
            if opened_here:
                self.close()

    def clear_personality_data(self, p_id):
        opened_here = False
        if self.conn is None:
            self.connect()
            opened_here = True

        try:
            cursor = self.conn.cursor()
            cursor.execute("DELETE FROM chunks WHERE personality_id = ?", (p_id,))
            cursor.execute("DELETE FROM qa_pairs WHERE personality_id = ?", (p_id,))
            self.conn.commit()
        finally:
            if opened_here:
                self.close()

    def add_chunks_batch(self, chunks_data):
        """
        chunks_data: list of tuples (personality_id, source, content)
        """
        opened_here = False
        if self.conn is None:
            self.connect()
            opened_here = True

        try:
            cursor = self.conn.cursor()
            cursor.executemany("""
                INSERT INTO chunks (personality_id, source, content)
                VALUES (?, ?, ?)
            """, chunks_data)
            self.conn.commit()
        finally:
            if opened_here:
                self.close()

    def add_qa_pairs_batch(self, qa_data):
        """
        qa_data: list of tuples (personality_id, source, instruction, response)
        """
        opened_here = False
        if self.conn is None:
            self.connect()
            opened_here = True

        try:
            cursor = self.conn.cursor()
            cursor.executemany("""
                INSERT INTO qa_pairs (personality_id, source, instruction, response)
                VALUES (?, ?, ?, ?)
            """, qa_data)
            self.conn.commit()
        finally:
            if opened_here:
                self.close()
