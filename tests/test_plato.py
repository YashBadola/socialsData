import pytest
from socials_data.core.manager import PersonalityManager
import os
import json

def test_plato_exists():
    manager = PersonalityManager()
    personalities = manager.list_personalities()
    assert "plato" in personalities

def test_plato_metadata():
    manager = PersonalityManager()
    metadata = manager.get_metadata("plato")
    assert metadata["name"] == "Plato"
    assert metadata["id"] == "plato"
    assert "The Republic" in [s["title"] for s in metadata["sources"]]

def test_plato_data_loaded():
    from socials_data import load_dataset
    dataset = load_dataset("plato")
    assert len(dataset) > 0

    # Check sample structure
    # Since we have 2 files, order is not guaranteed, but one of them should match
    sample = dataset[0]
    assert "text" in sample
    assert "source" in sample
    assert sample["source"] in ["republic.txt", "apology.txt"]

    assert isinstance(sample["text"], str)
    assert len(sample["text"]) > 100

def test_processed_file_exists():
    processed_path = os.path.join("socials_data", "personalities", "plato", "processed", "data.jsonl")
    assert os.path.exists(processed_path)

    with open(processed_path, 'r') as f:
        lines = f.readlines()
        assert len(lines) > 0
        first_entry = json.loads(lines[0])
        assert "text" in first_entry
        assert "source" in first_entry
