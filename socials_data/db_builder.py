import sqlite3
import json
from pathlib import Path
from socials_data.core.manager import PersonalityManager

class DatabaseBuilder:
    def __init__(self, db_path="philosophers.db"):
        self.db_path = db_path
        self.manager = PersonalityManager()

    def _init_db(self, conn):
        cursor = conn.cursor()

        # Personalities table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS personalities (
                id TEXT PRIMARY KEY,
                name TEXT,
                description TEXT,
                system_prompt TEXT,
                license TEXT
            )
        ''')

        # Sources table (from metadata)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sources (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                personality_id TEXT,
                title TEXT,
                type TEXT,
                url TEXT,
                FOREIGN KEY(personality_id) REFERENCES personalities(id)
            )
        ''')

        # Texts table (from data.jsonl)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS texts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                personality_id TEXT,
                source_file TEXT,
                content TEXT,
                FOREIGN KEY(personality_id) REFERENCES personalities(id)
            )
        ''')

        # QA Pairs table (from qa.jsonl)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS qa_pairs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                personality_id TEXT,
                instruction TEXT,
                response TEXT,
                source_file TEXT,
                FOREIGN KEY(personality_id) REFERENCES personalities(id)
            )
        ''')

        conn.commit()

    def build(self):
        print(f"Building database at {self.db_path}...")
        conn = sqlite3.connect(self.db_path)
        self._init_db(conn)
        cursor = conn.cursor()

        personalities = self.manager.list_personalities()

        for pid in personalities:
            print(f"Processing {pid}...")

            # 1. Load Metadata
            try:
                meta = self.manager.get_metadata(pid)
                cursor.execute('''
                    INSERT OR REPLACE INTO personalities (id, name, description, system_prompt, license)
                    VALUES (?, ?, ?, ?, ?)
                ''', (
                    meta.get("id", pid),
                    meta.get("name", ""),
                    meta.get("description", ""),
                    meta.get("system_prompt", ""),
                    meta.get("license", "")
                ))

                # Sources
                if "sources" in meta and isinstance(meta["sources"], list):
                    # Clear old sources for this personality to avoid duplicates on rebuild
                    cursor.execute("DELETE FROM sources WHERE personality_id = ?", (pid,))
                    for source in meta["sources"]:
                        cursor.execute('''
                            INSERT INTO sources (personality_id, title, type, url)
                            VALUES (?, ?, ?, ?)
                        ''', (
                            pid,
                            source.get("title", ""),
                            source.get("type", ""),
                            source.get("url", "")
                        ))

            except Exception as e:
                print(f"Error loading metadata for {pid}: {e}")
                continue

            # 2. Load Processed Texts
            p_dir = self.manager.base_dir / pid / "processed"
            data_file = p_dir / "data.jsonl"

            if data_file.exists():
                # Clear old texts
                cursor.execute("DELETE FROM texts WHERE personality_id = ?", (pid,))
                try:
                    with open(data_file, "r", encoding="utf-8") as f:
                        for line in f:
                            try:
                                record = json.loads(line)
                                cursor.execute('''
                                    INSERT INTO texts (personality_id, source_file, content)
                                    VALUES (?, ?, ?)
                                ''', (
                                    pid,
                                    record.get("source", ""),
                                    record.get("text", "")
                                ))
                            except json.JSONDecodeError:
                                continue
                except Exception as e:
                    print(f"Error reading data.jsonl for {pid}: {e}")

            # 3. Load QA Pairs
            qa_file = p_dir / "qa.jsonl"
            if qa_file.exists():
                # Clear old qa
                cursor.execute("DELETE FROM qa_pairs WHERE personality_id = ?", (pid,))
                try:
                    with open(qa_file, "r", encoding="utf-8") as f:
                        for line in f:
                            try:
                                record = json.loads(line)
                                cursor.execute('''
                                    INSERT INTO qa_pairs (personality_id, instruction, response, source_file)
                                    VALUES (?, ?, ?, ?)
                                ''', (
                                    pid,
                                    record.get("instruction", ""),
                                    record.get("response", ""),
                                    record.get("source", "")
                                ))
                            except json.JSONDecodeError:
                                continue
                except Exception as e:
                    print(f"Error reading qa.jsonl for {pid}: {e}")

        conn.commit()
        conn.close()
        print("Database build complete.")
