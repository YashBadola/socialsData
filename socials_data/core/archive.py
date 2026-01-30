import sqlite3
from pathlib import Path
import logging

class PhilosopherArchive:
    """
    A structured archive (database) for storing philosopher's works,
    concepts, and cross-references.
    """

    def __init__(self, db_path):
        """
        Initialize the archive at the given path.
        """
        self.db_path = Path(db_path)
        self.conn = None
        self._connect()
        self._create_schema()

    def _connect(self):
        """Establish connection to SQLite database."""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row

    def _create_schema(self):
        """Create the necessary tables if they don't exist."""
        cursor = self.conn.cursor()

        # Manuscripts: The source documents
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS manuscripts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year TEXT,
                description TEXT
            )
        ''')

        # Fragments: Text chunks derived from manuscripts
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS fragments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                manuscript_id INTEGER,
                text_content TEXT NOT NULL,
                sequence_order INTEGER,
                FOREIGN KEY (manuscript_id) REFERENCES manuscripts (id)
            )
        ''')

        # Lexicon: Philosophical terms and definitions
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS lexicon (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                term TEXT NOT NULL UNIQUE,
                definition TEXT,
                language_origin TEXT
            )
        ''')

        # References: Linking terms to fragments
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS references_map (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fragment_id INTEGER,
                lexicon_id INTEGER,
                notes TEXT,
                FOREIGN KEY (fragment_id) REFERENCES fragments (id),
                FOREIGN KEY (lexicon_id) REFERENCES lexicon (id)
            )
        ''')

        self.conn.commit()

    def add_manuscript(self, title, author, year=None, description=None):
        """Add a new manuscript to the archive."""
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO manuscripts (title, author, year, description) VALUES (?, ?, ?, ?)",
            (title, author, year, description)
        )
        self.conn.commit()
        return cursor.lastrowid

    def add_fragment(self, manuscript_id, text_content, sequence_order=0):
        """Add a text fragment."""
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO fragments (manuscript_id, text_content, sequence_order) VALUES (?, ?, ?)",
            (manuscript_id, text_content, sequence_order)
        )
        self.conn.commit()
        return cursor.lastrowid

    def add_term(self, term, definition, language_origin=None):
        """Add a term to the lexicon."""
        cursor = self.conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO lexicon (term, definition, language_origin) VALUES (?, ?, ?)",
                (term, definition, language_origin)
            )
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            # Term already exists, return its ID
            cursor.execute("SELECT id FROM lexicon WHERE term = ?", (term,))
            result = cursor.fetchone()
            return result['id'] if result else None

    def link_reference(self, fragment_id, lexicon_id, notes=None):
        """Link a fragment to a lexicon term."""
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO references_map (fragment_id, lexicon_id, notes) VALUES (?, ?, ?)",
            (fragment_id, lexicon_id, notes)
        )
        self.conn.commit()

    def query_term(self, term):
        """Find definitions and fragments associated with a term."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM lexicon WHERE term = ?", (term,))
        lex_entry = cursor.fetchone()

        if not lex_entry:
            return None

        result = {
            "term": lex_entry['term'],
            "definition": lex_entry['definition'],
            "origin": lex_entry['language_origin'],
            "fragments": []
        }

        cursor.execute('''
            SELECT f.text_content, m.title
            FROM fragments f
            JOIN references_map r ON f.id = r.fragment_id
            JOIN manuscripts m ON f.manuscript_id = m.id
            WHERE r.lexicon_id = ?
        ''', (lex_entry['id'],))

        rows = cursor.fetchall()
        for row in rows:
            result['fragments'].append({
                "text": row['text_content'],
                "source": row['title']
            })

        return result

    def close(self):
        """Close the database connection."""
        if self.conn:
            self.conn.close()
