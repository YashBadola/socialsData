import json
from pathlib import Path
from socials_data.core.loader import load_dataset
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
    assert "nicomachean_ethics_excerpts.txt" in sample["source"]

def test_aristotle_content_keywords():
    """Test that the content contains expected keywords."""
    dataset = load_dataset("aristotle")

    # Check the first few samples for relevant keywords
    found_concepts = False

    # Check first 20 samples
    for i in range(min(20, len(dataset))):
        text = dataset[i]["text"].lower()
        if any(w in text for w in ["virtue", "happiness", "mean", "political", "good"]):
            found_concepts = True

    assert found_concepts, "Did not find Aristotle concepts in the first 20 samples"

def test_aristotle_metadata():
    """Verify metadata file exists and is valid."""
    metadata_path = Path("socials_data/personalities/aristotle/metadata.json")
    assert metadata_path.exists()

    with open(metadata_path, "r") as f:
        data = json.load(f)

    assert data["id"] == "aristotle"
    assert "Aristotle" in data["name"]
    assert "Peripatetic" in data["system_prompt"]
