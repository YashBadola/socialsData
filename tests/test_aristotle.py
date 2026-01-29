import json
from pathlib import Path
from socials_data import load_dataset
import pytest

def test_aristotle_dataset_loads():
    """Test that the Aristotle dataset can be loaded via the loader."""
    dataset = load_dataset("aristotle")
    assert len(dataset) > 0

    # Check a sample
    sample = dataset[0]
    assert "text" in sample
    assert isinstance(sample["text"], str)
    assert len(sample["text"]) > 0
    assert "source" in sample
    assert "nicomachean_ethics_book_1.txt" in sample["source"]

def test_aristotle_content_keywords():
    """Test that the content contains expected keywords."""
    dataset = load_dataset("aristotle")

    # Since we only have one chunk currently, checking the first one is sufficient
    text = dataset[0]["text"].lower()

    expected_keywords = ["virtue", "happiness", "politics", "good", "art", "end"]
    for keyword in expected_keywords:
        assert keyword in text, f"Keyword '{keyword}' not found in dataset"

def test_aristotle_metadata():
    """Verify metadata file exists and is valid."""
    metadata_path = Path("socials_data/personalities/aristotle/metadata.json")
    assert metadata_path.exists()

    with open(metadata_path, "r") as f:
        data = json.load(f)

    assert data["id"] == "aristotle"
    assert "teleological" in data["system_prompt"]
