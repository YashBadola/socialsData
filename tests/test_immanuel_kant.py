import pytest
from socials_data.core.manager import PersonalityManager
import os
import json

def test_immanuel_kant_exists():
    manager = PersonalityManager()
    personalities = manager.list_personalities()
    assert "immanuel_kant" in personalities

def test_immanuel_kant_metadata():
    manager = PersonalityManager()
    metadata = manager.get_metadata("immanuel_kant")
    assert metadata["name"] == "Immanuel Kant"
    assert metadata["id"] == "immanuel_kant"
    source_titles = [s["title"] for s in metadata["sources"]]
    assert "Critique of Pure Reason" in source_titles
    assert "Groundwork of the Metaphysics of Morals" in source_titles

def test_immanuel_kant_data_loaded():
    # Depending on how load_dataset is implemented, it might look into installed package or source.
    # Since I did `pip install -e .`, it should work.

    from socials_data import load_dataset
    try:
        dataset = load_dataset("immanuel_kant")
        assert len(dataset) > 0

        sample = dataset[0]
        assert "text" in sample
        assert "source" in sample
        # We don't know which file is first, so check if it's one of them
        assert sample["source"] in ["critique_of_pure_reason_excerpts.txt", "groundwork_metaphysics_morals_excerpts.txt"]

        assert isinstance(sample["text"], str)
        assert len(sample["text"]) > 100
    except ImportError:
        pytest.skip("socials_data not importable")

def test_processed_file_exists():
    processed_path = os.path.join("socials_data", "personalities", "immanuel_kant", "processed", "data.jsonl")
    assert os.path.exists(processed_path)

    with open(processed_path, 'r') as f:
        lines = f.readlines()
        assert len(lines) > 0
        first_entry = json.loads(lines[0])
        assert "text" in first_entry
        assert "source" in first_entry
