import os
import pytest
from socials_data.core.loader import load_dataset

def test_load_kierkegaard_dataset():
    """Test that the Søren Kierkegaard dataset can be loaded and contains valid data."""
    dataset = load_dataset("soren_kierkegaard")

    # Check if dataset is not empty
    assert len(dataset) > 0, "Dataset should not be empty"

    # Check the structure of the first item
    first_item = dataset[0]
    assert "text" in first_item, "Item should contain 'text' field"
    assert "source" in first_item, "Item should contain 'source' field"

    # Check content of the text
    text = first_item["text"]
    assert isinstance(text, str), "Text should be a string"
    assert len(text) > 0, "Text should not be empty"

    # Check sources
    sources = set(item["source"] for item in dataset)
    expected_sources = {"fear_and_trembling.txt", "sickness_unto_death.txt"}

    # We check if the expected sources are present
    assert expected_sources.issubset(sources), f"Missing sources: {expected_sources - sources}"

    # Specific keywords we expect in Kierkegaard's text
    keywords = ["Abraham", "paradox", "despair", "self", "synthesis", "faith"]
    found_keywords = False

    # Check all items for keywords
    all_text = " ".join([item["text"] for item in dataset])

    for keyword in keywords:
        assert keyword in all_text, f"Keyword '{keyword}' not found in dataset"

if __name__ == "__main__":
    test_load_kierkegaard_dataset()
