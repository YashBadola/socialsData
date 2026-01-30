import pytest
import sys
from pathlib import Path
import sqlite3

# Ensure we can import socials_data
repo_root = Path(__file__).parent.parent
sys.path.append(str(repo_root))

from socials_data.core.archive import PhilosopherArchive

def test_aristotle_archive_exists():
    db_path = repo_root / "socials_data" / "personalities" / "aristotle" / "processed" / "knowledge.db"
    assert db_path.exists(), "Aristotle's archive database was not found."

def test_aristotle_archive_query():
    db_path = repo_root / "socials_data" / "personalities" / "aristotle" / "processed" / "knowledge.db"
    archive = PhilosopherArchive(db_path)

    # Query for the term 'good'
    result = archive.query_term("good")

    assert result is not None, "Term 'good' not found in archive."
    assert result['term'] == "good"
    assert "aim" in result['definition']

    # Check fragments
    assert len(result['fragments']) > 0, "No fragments found for term 'good'."
    first_fragment = result['fragments'][0]
    assert "Nicomachean Ethics" in first_fragment['source']

    archive.close()

if __name__ == "__main__":
    test_aristotle_archive_exists()
    test_aristotle_archive_query()
    print("All Aristotle archive tests passed.")
