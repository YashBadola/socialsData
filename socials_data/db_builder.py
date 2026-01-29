import sqlite3
import json
import logging
from pathlib import Path
from socials_data.core.manager import PersonalityManager

def init_db(db_path):
    """Initialize the SQLite database with the required schema."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Enable foreign keys
    cursor.execute("PRAGMA foreign_keys = ON;")

    # Table: personalities
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS personalities (
        id TEXT PRIMARY KEY,
        name TEXT,
        description TEXT,
        system_prompt TEXT,
        license TEXT
    )
    """)

    # Table: sources
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sources (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        personality_id TEXT,
        title TEXT,
        url TEXT,
        type TEXT,
        FOREIGN KEY (personality_id) REFERENCES personalities(id)
    )
    """)

    # Table: documents (from data.jsonl)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS documents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        personality_id TEXT,
        content TEXT,
        source_filename TEXT,
        FOREIGN KEY (personality_id) REFERENCES personalities(id)
    )
    """)

    # Table: interactions (from qa.jsonl)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS interactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        personality_id TEXT,
        instruction TEXT,
        response TEXT,
        source_filename TEXT,
        FOREIGN KEY (personality_id) REFERENCES personalities(id)
    )
    """)

    conn.commit()
    return conn

def process_personality(cursor, personality_id, personality_dir):
    """Reads data for a single personality and inserts into the DB."""
    personality_dir = Path(personality_dir)
    metadata_file = personality_dir / "metadata.json"

    if not metadata_file.exists():
        logging.warning(f"Metadata not found for {personality_id}, skipping.")
        return

    # 1. Insert Personality
    with open(metadata_file, "r", encoding="utf-8") as f:
        meta = json.load(f)

    cursor.execute("""
    INSERT OR REPLACE INTO personalities (id, name, description, system_prompt, license)
    VALUES (?, ?, ?, ?, ?)
    """, (
        meta.get("id", personality_id),
        meta.get("name"),
        meta.get("description"),
        meta.get("system_prompt"),
        meta.get("license")
    ))

    # 2. Insert Sources
    sources = meta.get("sources", [])
    for source in sources:
        cursor.execute("""
        INSERT INTO sources (personality_id, title, url, type)
        VALUES (?, ?, ?, ?)
        """, (
            personality_id,
            source.get("title"),
            source.get("url"),
            source.get("type")
        ))

    # 3. Insert Documents
    data_file = personality_dir / "processed" / "data.jsonl"
    if data_file.exists():
        with open(data_file, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    record = json.loads(line)
                    cursor.execute("""
                    INSERT INTO documents (personality_id, content, source_filename)
                    VALUES (?, ?, ?)
                    """, (
                        personality_id,
                        record.get("text"),
                        record.get("source")
                    ))
                except json.JSONDecodeError:
                    continue

    # 4. Insert Interactions
    qa_file = personality_dir / "processed" / "qa.jsonl"
    if qa_file.exists():
        with open(qa_file, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    record = json.loads(line)
                    cursor.execute("""
                    INSERT INTO interactions (personality_id, instruction, response, source_filename)
                    VALUES (?, ?, ?, ?)
                    """, (
                        personality_id,
                        record.get("instruction"),
                        record.get("response"),
                        record.get("source")
                    ))
                except json.JSONDecodeError:
                    continue

def build_database(output_path="socials_data/philosophers.db"):
    """Main function to build the database from all personalities."""
    manager = PersonalityManager()
    personalities = manager.list_personalities()

    output_path = Path(output_path)
    # Ensure directory exists
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Remove existing db to start fresh
    if output_path.exists():
        output_path.unlink()

    conn = init_db(output_path)
    cursor = conn.cursor()

    print(f"Building database at {output_path}...")

    for pid in personalities:
        print(f"Processing {pid}...")
        p_dir = manager.base_dir / pid
        process_personality(cursor, pid, p_dir)

    conn.commit()
    conn.close()
    print("Database build complete.")

if __name__ == "__main__":
    build_database()
