import json
from pathlib import Path
from socials_data.core.loader import load_dataset
import pytest

def test_epictetus_dataset_loads():
    """Test that the Epictetus dataset can be loaded via the loader."""
    dataset = load_dataset("epictetus")
    assert len(dataset) > 0

    # Check a sample
    sample = dataset[0]
    assert "text" in sample
    assert isinstance(sample["text"], str)
    assert len(sample["text"]) > 0
    assert "source" in sample
    assert "enchiridion.txt" in sample["source"]

def test_epictetus_content_keywords():
    """Test that the content contains expected keywords."""
    dataset = load_dataset("epictetus")

    found_keywords = False

    # We only have one big chunk currently, but let's iterate nicely
    for i in range(len(dataset)):
        text = dataset[i]["text"].lower()
        if "control" in text and "opinion" in text and "desire" in text:
            found_keywords = True
            break

    assert found_keywords, "Did not find expected Stoic keywords in the dataset"

def test_epictetus_metadata():
    """Verify metadata file exists and is valid."""
    metadata_path = Path("socials_data/personalities/epictetus/metadata.json")
    assert metadata_path.exists()

    with open(metadata_path, "r") as f:
        data = json.load(f)

    assert data["id"] == "epictetus"
    assert "Stoic" in data["system_prompt"]
    assert "Enchiridion" in data["sources"][0]["title"]
