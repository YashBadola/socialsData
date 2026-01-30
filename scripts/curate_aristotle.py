import sys
from pathlib import Path

# Add repo root to path so we can import socials_data
repo_root = Path(__file__).parent.parent
sys.path.append(str(repo_root))

from socials_data.core.archive import PhilosopherArchive

def curate():
    print("Initializing Aristotle's Archive...")

    # Paths
    base_dir = repo_root / "socials_data" / "personalities" / "aristotle"
    raw_file = base_dir / "raw" / "nicomachean_ethics.txt"
    db_path = base_dir / "processed" / "knowledge.db"

    # Ensure processed directory exists
    db_path.parent.mkdir(parents=True, exist_ok=True)

    # Initialize Archive
    archive = PhilosopherArchive(db_path)

    # Add Manuscript
    print("Adding manuscript: Nicomachean Ethics...")
    manuscript_id = archive.add_manuscript(
        title="Nicomachean Ethics",
        author="Aristotle",
        year="340 BC",
        description="Aristotle's best-known work on ethics."
    )

    # Read Raw Text
    if not raw_file.exists():
        print(f"Error: {raw_file} not found.")
        return

    with open(raw_file, "r", encoding="utf-8") as f:
        text = f.read()

    # Split into paragraphs/fragments
    paragraphs = [p.strip() for p in text.split('\n') if p.strip()]

    print(f"Processing {len(paragraphs)} fragments...")

    # Add Fragments and scan for concepts
    fragment_ids = []
    for i, para in enumerate(paragraphs):
        fid = archive.add_fragment(manuscript_id, para, sequence_order=i)
        fragment_ids.append((fid, para))

    # Define Lexicon (Simulated Knowledge Extraction)
    print("Defining Lexicon...")
    terms = [
        {
            "term": "good",
            "definition": "That at which all things aim.",
            "origin": "Greek: agathon"
        },
        {
            "term": "end",
            "definition": "The goal or purpose of an action (telos).",
            "origin": "Greek: telos"
        },
        {
            "term": "politics",
            "definition": "The master science of the good for man.",
            "origin": "Greek: politike"
        },
        {
            "term": "science",
            "definition": "Systematic knowledge (episteme).",
            "origin": "Greek: episteme"
        }
    ]

    term_ids = {}
    for t in terms:
        tid = archive.add_term(t["term"], t["definition"], t["origin"])
        term_ids[t["term"]] = tid

    # Cross-Reference
    print("Cross-referencing...")
    count = 0
    for fid, text in fragment_ids:
        text_lower = text.lower()
        for term, tid in term_ids.items():
            if term in text_lower:
                archive.link_reference(fid, tid, notes=f"Mention of '{term}' in text.")
                count += 1

    print(f"Created {count} cross-references.")
    archive.close()
    print("Curation complete. Archive stored at:", db_path)

if __name__ == "__main__":
    curate()
