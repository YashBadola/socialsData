import pytest
from socials_data.core.loader import load_dataset
from pathlib import Path
import json

def test_aristotle_dataset_exists():
    """Test that the Aristotle dataset can be loaded."""
    try:
        dataset = load_dataset("aristotle")
    except Exception as e:
        pytest.fail(f"Failed to load dataset: {e}")

    assert len(dataset) > 0
    assert "text" in dataset[0]

    # Check that the text comes from our raw files
    # The loader returns a dataset object, which is iterable
    sources = set(item['source'] for item in dataset)
    expected_sources = {'nicomachean_ethics.txt', 'politics.txt', 'metaphysics.txt'}
    # We check intersection because we might have extra data or not all chunks, but
    # since we have very small files, we expect all of them.
    assert expected_sources.issubset(sources)

def test_aristotle_metadata():
    """Test that metadata is correct."""
    metadata_path = Path("socials_data/personalities/aristotle/metadata.json")
    assert metadata_path.exists()

    with open(metadata_path, 'r') as f:
        metadata = json.load(f)

    assert metadata['name'] == "Aristotle"
    assert metadata['id'] == "aristotle"

def test_aristotle_qa():
    """Test that the Q&A data is present and correct."""
    # The loader currently defaults to 'data.jsonl', so we manually check the file for now
    # or if the loader supports splits, we use that.
    # Looking at loader.py, it takes a split arg but it defaults to train and loads data.jsonl.
    # It doesn't seem to support loading qa.jsonl easily via the main function yet (comment in README confirms this).

    qa_path = Path("socials_data/personalities/aristotle/processed/qa.jsonl")
    assert qa_path.exists()

    with open(qa_path, 'r') as f:
        lines = f.readlines()

    assert len(lines) >= 5
    for line in lines:
        data = json.loads(line)
        assert "instruction" in data
        assert "response" in data
