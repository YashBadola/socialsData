import pytest
from socials_data.core.manager import PersonalityManager
from socials_data.core.processor import TextDataProcessor
import shutil
import json

def test_immanuel_kant_processing():
    manager = PersonalityManager()

    # Check if personality exists
    assert "immanuel_kant" in manager.list_personalities()

    # Get path
    personality_dir = manager.base_dir / "immanuel_kant"
    assert personality_dir.exists()

    # Check metadata
    meta = manager.get_metadata("immanuel_kant")
    assert meta["name"] == "Immanuel Kant"
    assert "Critique of Pure Reason" in [s["title"] for s in meta["sources"]]

    # Run processing (already run in manual step, but good to test programmatically)
    # We can skip QA for the test to avoid API key issues
    processor = TextDataProcessor()
    processor.process(personality_dir, skip_qa=True)

    processed_file = personality_dir / "processed" / "data.jsonl"
    assert processed_file.exists()

    with open(processed_file, "r") as f:
        lines = f.readlines()
        assert len(lines) >= 2 # We added 2 files

        # Verify content
        found_critique = False
        found_groundwork = False
        for line in lines:
            data = json.loads(line)
            if "critique_excerpt.txt" in data["source"]:
                found_critique = True
                assert "Pure Knowledge" in data["text"] or "Pure and Empirical Knowledge" in data["text"]
            if "groundwork_excerpt.txt" in data["source"]:
                found_groundwork = True
                assert "Ancient Greek philosophy" in data["text"]

        assert found_critique
        assert found_groundwork
