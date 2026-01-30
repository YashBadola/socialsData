from socials_data import load_dataset
import pytest

def test_michel_foucault_dataset():
    # Load the dataset
    ds = load_dataset("michel_foucault")

    # We expect at least one item
    assert len(ds) >= 1

    # Check content
    all_text = " ".join([item["text"] for item in ds])
    assert "Panopticism" in all_text or "central tower" in all_text
    assert "panoptic mechanism" in all_text
