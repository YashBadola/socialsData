import json
from pathlib import Path
from socials_data.core.loader import load_dataset
import pytest

def test_soren_kierkegaard_dataset_loads():
    """Test that the Søren Kierkegaard dataset can be loaded via the loader."""
    dataset = load_dataset("soren_kierkegaard")
    assert len(dataset) > 0

    # Check a sample
    sample = dataset[0]
    assert "text" in sample
    assert isinstance(sample["text"], str)
    assert len(sample["text"]) > 0
    assert "source" in sample

def test_soren_kierkegaard_content_keywords():
    """Test that the content contains expected keywords."""
    dataset = load_dataset("soren_kierkegaard")

    found_despair = False
    found_faith = False

    # Check all samples since our dataset is small
    for i in range(len(dataset)):
        text = dataset[i]["text"].lower()
        if "despair" in text:
            found_despair = True
        if "faith" in text or "abraham" in text:
            found_faith = True

    assert found_despair, "Did not find 'despair' in the samples"
    assert found_faith, "Did not find 'faith' or 'abraham' in the samples"

def test_soren_kierkegaard_metadata():
    """Verify metadata file exists and is valid."""
    metadata_path = Path("socials_data/personalities/soren_kierkegaard/metadata.json")
    assert metadata_path.exists()

    with open(metadata_path, "r") as f:
        data = json.load(f)

    assert data["id"] == "soren_kierkegaard"
    assert "existentialist" in data["description"]
