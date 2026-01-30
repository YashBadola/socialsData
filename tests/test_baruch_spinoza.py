import pytest
from socials_data.core.manager import PersonalityManager
import os
import json

def test_baruch_spinoza_exists():
    manager = PersonalityManager()
    personalities = manager.list_personalities()
    assert "baruch_spinoza" in personalities

def test_baruch_spinoza_metadata():
    manager = PersonalityManager()
    metadata = manager.get_metadata("baruch_spinoza")
    assert metadata["name"] == "Baruch Spinoza"
    assert metadata["id"] == "baruch_spinoza"
    titles = [s["title"] for s in metadata["sources"]]
    assert "Ethics" in titles
    assert "Tractatus Theologico-Politicus" in titles

def test_baruch_spinoza_data_loaded():
    from socials_data import load_dataset
    dataset = load_dataset("baruch_spinoza")
    assert len(dataset) > 0

    # We have two files, so dataset should have at least 2 entries if processed correctly as whole file chunks
    assert len(dataset) >= 2

    # Check sample structure
    # We can iterate to find specific sources
    sources = set()
    for sample in dataset:
        assert "text" in sample
        assert "source" in sample
        sources.add(sample["source"])
        assert isinstance(sample["text"], str)
        assert len(sample["text"]) > 100

    assert "ethics_part1.txt" in sources
    assert "tractatus_preface.txt" in sources

def test_processed_file_exists():
    processed_path = os.path.join("socials_data", "personalities", "baruch_spinoza", "processed", "data.jsonl")
    assert os.path.exists(processed_path)

    with open(processed_path, 'r') as f:
        lines = f.readlines()
        assert len(lines) >= 2

        # Verify JSON structure
        for line in lines:
            entry = json.loads(line)
            assert "text" in entry
            assert "source" in entry
