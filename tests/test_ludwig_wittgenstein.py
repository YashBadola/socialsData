from socials_data import load_dataset
import pytest

def test_ludwig_wittgenstein_load():
    # Load the dataset
    dataset = load_dataset("ludwig_wittgenstein")

    # Check if it has data
    assert len(dataset) > 0

    # Check content of first item (it might be Editor's Note or similar, but let's check keys)
    assert "text" in dataset[0]

    # Check if we can find some characteristic text
    # Since we are using the processed data which chunks by file or line, we might need to search
    found = False
    for item in dataset:
        if "Whereof one cannot speak" in item['text']:
            found = True
            break

    assert found, "Famous quote not found in dataset"

def test_ludwig_wittgenstein_qa():
    # We manually created QA, so it should be loadable if the loader supports it
    # Currently load_dataset defaults to 'text', but we can check the file manually or if API supports it
    # Looking at README: "Note: load_dataset currently defaults to 'text', updates pending for 'qa' split support"
    # So we might not be able to load QA via load_dataset yet.
    # Let's just check the file exists and is valid jsonl
    import json
    import os

    qa_path = "socials_data/personalities/ludwig_wittgenstein/processed/qa.jsonl"
    assert os.path.exists(qa_path)

    with open(qa_path, 'r') as f:
        lines = f.readlines()
        assert len(lines) > 0
        first = json.loads(lines[0])
        assert "instruction" in first
        assert "response" in first
