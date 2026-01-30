import os
import pytest
from socials_data.core.loader import load_dataset

def test_load_aristotle_dataset():
    """Test that the Aristotle dataset can be loaded and contains valid data."""
    # Ensure the processed file exists before trying to load
    processed_path = "socials_data/personalities/aristotle/processed/data.jsonl"
    assert os.path.exists(processed_path), f"Processed data file not found at {processed_path}"

    dataset = load_dataset("aristotle")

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
    expected_sources = {"nicomachean_ethics.txt", "politics.txt"}

    # The dataset might be chunked, so we expect at least one of these sources to be present
    # creating a non-empty intersection
    assert not sources.isdisjoint(expected_sources), f"None of the expected sources {expected_sources} found. Found: {sources}"

    # Specific keywords we expect in Aristotle's text
    # "virtue", "mean" (as in golden mean), "state", "political", "good"
    keywords = ["virtue", "mean", "state", "political", "good", "happiness"]
    found_keywords = False

    # Check a sample of items to avoid long test times if dataset is huge
    # But usually these are small enough.
    for item in dataset:
        for keyword in keywords:
            if keyword in item["text"].lower():
                found_keywords = True
                break
        if found_keywords:
            break

    assert found_keywords, f"Did not find expected keywords {keywords} in the dataset"

if __name__ == "__main__":
    test_load_aristotle_dataset()
