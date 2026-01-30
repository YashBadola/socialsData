import pytest
from socials_data.core.loader import load_dataset

def test_load_aristotle_dataset():
    dataset = load_dataset("aristotle")
    assert dataset is not None
    assert len(dataset) > 0
    # Check for some content
    assert any("Aristotle" in item["text"] for item in dataset)

def test_load_aristotle_qa():
    # Currently load_dataset defaults to text, but we can inspect the file or if the loader supports it.
    # The loader in README says: # Load Q&A data (if available) (Note: load_dataset currently defaults to 'text', updates pending for 'qa' split support)
    # So we might not be able to load QA via load_dataset yet if it's not implemented.
    # But we can check if the file exists and has content.
    import os
    qa_path = "socials_data/personalities/aristotle/processed/qa.jsonl"
    assert os.path.exists(qa_path)
    with open(qa_path, "r") as f:
        content = f.read()
        assert "happiness" in content
