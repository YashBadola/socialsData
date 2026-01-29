import sqlite3
import json
from pathlib import Path
from socials_data.core.manager import PersonalityManager

DB_PATH = Path(__file__).parent.parent / "socials.db"

class DatabaseManager:
    def __init__(self, db_path=None):
        self.db_path = Path(db_path) if db_path else DB_PATH
        self.manager = PersonalityManager()

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def init_db(self):
        conn = self.get_connection()
        cursor = conn.cursor()

        # Personalities Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS personalities (
                id TEXT PRIMARY KEY,
                name TEXT,
                description TEXT,
                system_prompt TEXT
            )
        ''')

        # Data Chunks Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS data_chunks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                personality_id TEXT,
                source TEXT,
                text TEXT,
                FOREIGN KEY(personality_id) REFERENCES personalities(id)
            )
        ''')

        # QA Pairs Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS qa_pairs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                personality_id TEXT,
                source TEXT,
                instruction TEXT,
                response TEXT,
                FOREIGN KEY(personality_id) REFERENCES personalities(id)
            )
        ''')

        conn.commit()
        conn.close()
        print(f"Database initialized at {self.db_path}")

    def sync_personality(self, personality_id):
        # Verify personality exists
        try:
            meta = self.manager.get_metadata(personality_id)
        except FileNotFoundError:
            print(f"Personality '{personality_id}' not found.")
            return

        conn = self.get_connection()
        cursor = conn.cursor()

        # Upsert Personality
        cursor.execute('''
            INSERT INTO personalities (id, name, description, system_prompt)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                name=excluded.name,
                description=excluded.description,
                system_prompt=excluded.system_prompt
        ''', (meta['id'], meta['name'], meta['description'], meta.get('system_prompt', '')))

        # Clear existing data for this personality to avoid duplicates on re-sync
        cursor.execute('DELETE FROM data_chunks WHERE personality_id = ?', (personality_id,))
        cursor.execute('DELETE FROM qa_pairs WHERE personality_id = ?', (personality_id,))

        # Load Data Chunks
        processed_dir = self.manager.base_dir / personality_id / "processed"
        data_file = processed_dir / "data.jsonl"

        if data_file.exists():
            with open(data_file, 'r', encoding='utf-8') as f:
                for line in f:
                    try:
                        record = json.loads(line)
                        cursor.execute('''
                            INSERT INTO data_chunks (personality_id, source, text)
                            VALUES (?, ?, ?)
                        ''', (personality_id, record.get('source', 'unknown'), record.get('text', '')))
                    except json.JSONDecodeError:
                        continue
        else:
             print(f"No processed data found for {personality_id}. Run 'process' first.")

        # Load QA Pairs
        qa_file = processed_dir / "qa.jsonl"
        if qa_file.exists():
            with open(qa_file, 'r', encoding='utf-8') as f:
                for line in f:
                    try:
                        record = json.loads(line)
                        cursor.execute('''
                            INSERT INTO qa_pairs (personality_id, source, instruction, response)
                            VALUES (?, ?, ?, ?)
                        ''', (personality_id, record.get('source', 'unknown'), record.get('instruction', ''), record.get('response', '')))
                    except json.JSONDecodeError:
                        continue

        conn.commit()
        conn.close()
        print(f"Synced {personality_id} to database.")
