import sqlite3
import json
from pathlib import Path
from socials_data.core.manager import PersonalityManager

class SocialsDatabase:
    def __init__(self, db_path="socials.db"):
        self.db_path = db_path
        self.conn = None
        self._connect()
        self._init_schema()

    def _connect(self):
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row

    def _init_schema(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS personalities (
                id TEXT PRIMARY KEY,
                name TEXT,
                description TEXT,
                system_prompt TEXT,
                license TEXT
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sources (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                personality_id TEXT,
                title TEXT,
                type TEXT,
                url TEXT,
                FOREIGN KEY(personality_id) REFERENCES personalities(id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chunks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                personality_id TEXT,
                source_name TEXT,
                text TEXT,
                FOREIGN KEY(personality_id) REFERENCES personalities(id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS qa_pairs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                personality_id TEXT,
                source_name TEXT,
                instruction TEXT,
                response TEXT,
                FOREIGN KEY(personality_id) REFERENCES personalities(id)
            )
        """)
        self.conn.commit()

    def add_personality(self, meta):
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT OR REPLACE INTO personalities (id, name, description, system_prompt, license)
            VALUES (?, ?, ?, ?, ?)
        """, (meta["id"], meta["name"], meta["description"], meta.get("system_prompt"), meta.get("license")))

        # Sources
        # Clear existing sources for this personality to avoid dupes on re-sync
        cursor.execute("DELETE FROM sources WHERE personality_id = ?", (meta["id"],))
        for source in meta.get("sources", []):
            cursor.execute("""
                INSERT INTO sources (personality_id, title, type, url)
                VALUES (?, ?, ?, ?)
            """, (meta["id"], source.get("title"), source.get("type"), source.get("url")))

        self.conn.commit()

    def add_chunks(self, personality_id, chunks):
        cursor = self.conn.cursor()
        # Clear existing chunks? Maybe yes, for sync.
        cursor.execute("DELETE FROM chunks WHERE personality_id = ?", (personality_id,))
        for chunk in chunks:
            cursor.execute("""
                INSERT INTO chunks (personality_id, source_name, text)
                VALUES (?, ?, ?)
            """, (personality_id, chunk.get("source"), chunk.get("text")))
        self.conn.commit()

    def add_qa_pairs(self, personality_id, pairs):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM qa_pairs WHERE personality_id = ?", (personality_id,))
        for pair in pairs:
            cursor.execute("""
                INSERT INTO qa_pairs (personality_id, source_name, instruction, response)
                VALUES (?, ?, ?, ?)
            """, (personality_id, pair.get("source"), pair.get("instruction"), pair.get("response")))
        self.conn.commit()

    def sync_from_filesystem(self):
        manager = PersonalityManager()
        personalities = manager.list_personalities()

        print(f"Syncing {len(personalities)} personalities to database...")

        for pid in personalities:
            # Metadata
            try:
                meta = manager.get_metadata(pid)
                self.add_personality(meta)

                # Processed Data (Chunks)
                processed_file = manager.base_dir / pid / "processed" / "data.jsonl"
                chunks = []
                if processed_file.exists():
                    with open(processed_file, "r") as f:
                        for line in f:
                            try:
                                chunks.append(json.loads(line))
                            except json.JSONDecodeError:
                                pass
                    self.add_chunks(pid, chunks)

                # QA Data
                qa_file = manager.base_dir / pid / "processed" / "qa.jsonl"
                qa_pairs = []
                if qa_file.exists():
                    with open(qa_file, "r") as f:
                        for line in f:
                            try:
                                qa_pairs.append(json.loads(line))
                            except json.JSONDecodeError:
                                pass
                    self.add_qa_pairs(pid, qa_pairs)

            except Exception as e:
                print(f"Error syncing {pid}: {e}")

    def close(self):
        if self.conn:
            self.conn.close()
