import click
from socials_data.core.manager import PersonalityManager
from socials_data.core.processor import TextDataProcessor
import os
import json

@click.group()
def main():
    """socials-data CLI tool."""
    pass

@main.command()
def list():
    """List all available personalities."""
    manager = PersonalityManager()
    personalities = manager.list_personalities()
    if not personalities:
        click.echo("No personalities found.")
    else:
        for p in personalities:
            click.echo(f"- {p}")

@main.command()
@click.argument("name")
def add(name):
    """Add a new personality."""
    manager = PersonalityManager()
    try:
        pid = manager.create_personality(name)
        click.echo(f"Created personality '{name}' with ID '{pid}'")
    except Exception as e:
        click.echo(f"Error: {e}")

@main.command()
@click.argument("personality_id")
@click.option("--skip-qa", is_flag=True, help="Skip Q&A generation to save costs.")
def process(personality_id, skip_qa):
    """Process raw data for a personality."""
    manager = PersonalityManager()
    # Check if exists
    try:
        manager.get_metadata(personality_id)
    except FileNotFoundError:
        click.echo(f"Error: Personality '{personality_id}' not found.")
        return

    processor = TextDataProcessor()
    # We construct the path manually or ask manager for it.
    # Manager knows the base dir.
    personality_dir = manager.base_dir / personality_id

    click.echo(f"Processing data for {personality_id}...")
    processor.process(personality_dir, skip_qa=skip_qa)
    click.echo(f"Done. Data saved to {personality_dir}/processed/data.jsonl")

    # Check if QA file was created and notify user
    qa_file = personality_dir / "processed" / "qa.jsonl"
    if qa_file.exists() and qa_file.stat().st_size > 0:
        click.echo(f"Done. Q&A data saved to {qa_file}")
    elif not skip_qa and processor.llm_processor.client is None and os.environ.get("OPENAI_API_KEY"):
         # If key is present but client is None, it means import failed.
         click.echo("Warning: OPENAI_API_KEY present but 'openai' package issues prevented Q&A generation.")
    elif not skip_qa and processor.llm_processor.client is None:
         click.echo("Info: No Q&A generated (OPENAI_API_KEY not found).")

@main.command(name="generate-qa")
@click.argument("personality_id")
def generate_qa(personality_id):
    """Generate Q&A pairs for an existing processed dataset."""
    manager = PersonalityManager()
    try:
        manager.get_metadata(personality_id)
    except FileNotFoundError:
        click.echo(f"Error: Personality '{personality_id}' not found.")
        return

    processor = TextDataProcessor()
    personality_dir = manager.base_dir / personality_id

    click.echo(f"Generating Q&A for {personality_id}...")
    processor.generate_qa_only(personality_dir)

@main.command(name="init-db")
def init_db():
    """Initialize the SQLite database."""
    from socials_data.core.database import DatabaseManager
    db = DatabaseManager()
    try:
        db.init_db()
        click.echo(f"Database initialized at {db.db_path}")
    except Exception as e:
        click.echo(f"Error initializing database: {e}")

@main.command(name="sync-db")
@click.argument("personality_id")
def sync_db(personality_id):
    """Sync processed data to the SQLite database."""
    from socials_data.core.database import DatabaseManager

    manager = PersonalityManager()

    with DatabaseManager() as db:
        if personality_id.lower() == "all":
            pids = manager.list_personalities()
        else:
            pids = [personality_id]

        for pid in pids:
            try:
                meta = manager.get_metadata(pid)
                click.echo(f"Syncing {pid}...")

                # Sync personality info
                db.add_personality(
                    pid,
                    meta.get("name"),
                    meta.get("description"),
                    meta.get("system_prompt"),
                    meta.get("sources")
                )

                # Clear old data
                db.clear_personality_data(pid)

                personality_dir = manager.base_dir / pid
                processed_dir = personality_dir / "processed"

                # Sync chunks
                data_file = processed_dir / "data.jsonl"
                if data_file.exists():
                    chunks_batch = []
                    with open(data_file, "r") as f:
                        for line in f:
                            try:
                                record = json.loads(line)
                                chunks_batch.append((pid, record.get("source"), record.get("text")))
                            except json.JSONDecodeError as e:
                                click.echo(f"Warning: JSON decode error in data.jsonl: {e}")
                                continue
                    if chunks_batch:
                        db.add_chunks_batch(chunks_batch)
                    click.echo(f"  - Synced {len(chunks_batch)} data chunks.")

                # Sync QA
                qa_file = processed_dir / "qa.jsonl"
                if qa_file.exists():
                    qa_batch = []
                    with open(qa_file, "r") as f:
                        for line in f:
                            try:
                                record = json.loads(line)
                                qa_batch.append((
                                    pid,
                                    record.get("source"),
                                    record.get("instruction"),
                                    record.get("response")
                                ))
                            except json.JSONDecodeError as e:
                                click.echo(f"Warning: JSON decode error in qa.jsonl: {e}")
                                continue
                    if qa_batch:
                        db.add_qa_pairs_batch(qa_batch)
                    click.echo(f"  - Synced {len(qa_batch)} QA pairs.")

            except Exception as e:
                click.echo(f"Error syncing {pid}: {e}")

if __name__ == "__main__":
    main()
