import pytest
from socials_data import load_dataset
import os
import json

def test_load_russell_dataset():
    """Test that the Bertrand Russell dataset can be loaded and contains valid data."""
    dataset = load_dataset("bertrand_russell")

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
    expected_sources = {"problems_of_philosophy.txt", "history_western_philosophy.txt"}

    # We expect our sources to be present
    assert expected_sources.intersection(sources), f"Expected sources not found. Found: {sources}"

    # Specific keywords we expect in Russell's text
    keywords = ["philosophy", "certainty", "science", "theology", "No Man's Land"]
    found_keywords = False
    for item in dataset:
        for keyword in keywords:
            if keyword in item["text"]:
                found_keywords = True
                break
        if found_keywords:
            break

    assert found_keywords, "Did not find expected keywords in the dataset"

def test_russell_qa_exists():
    """Test that the manual Q&A file exists and is valid JSONL."""
    # We need to construct the path to verify the file directly since load_dataset might not load QA yet
    # (README says "load_dataset currently defaults to 'text', updates pending for 'qa' split support")

    # Assuming the test is run from root or we can find the file relative to the package
    # Using relative path assuming we are running from repo root
    qa_path = os.path.join("socials_data", "personalities", "bertrand_russell", "processed", "qa.jsonl")

    assert os.path.exists(qa_path), f"QA file not found at {qa_path}"

    with open(qa_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        assert len(lines) > 0, "QA file should not be empty"

        for line in lines:
            data = json.loads(line)
            assert "instruction" in data
            assert "response" in data
            assert "source" in data

if __name__ == "__main__":
    test_load_russell_dataset()
    test_russell_qa_exists()
