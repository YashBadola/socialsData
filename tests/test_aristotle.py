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
    # It could be either ethics or politics
    assert "nicomachean_ethics.txt" in sample["source"] or "politics.txt" in sample["source"]

def test_aristotle_content_keywords():
    """Test that the content contains expected keywords."""
    dataset = load_dataset("aristotle")

    found_ethics_concept = False
    found_politics_concept = False

    # Check all samples
    for i in range(len(dataset)):
        text = dataset[i]["text"].lower()
        if any(w in text for w in ["happiness", "virtue", "mean", "good"]):
            found_ethics_concept = True
        if any(w in text for w in ["city", "state", "citizen", "government", "constitution"]):
            found_politics_concept = True

    assert found_ethics_concept, "Did not find Ethics concepts"
    assert found_politics_concept, "Did not find Politics concepts"

def test_aristotle_metadata():
    """Verify metadata file exists and is valid."""
    metadata_path = Path("socials_data/personalities/aristotle/metadata.json")
    assert metadata_path.exists()

    with open(metadata_path, "r") as f:
        data = json.load(f)

    assert data["id"] == "aristotle"
    assert "Aristotle" in data["name"]
    assert "Lyceum" in data["description"]
