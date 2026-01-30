import pytest
from socials_data.core.loader import load_dataset
from socials_data.core.manager import PersonalityManager

def test_aristotle_dataset_structure():
    # Test that the dataset can be loaded
    dataset = load_dataset('aristotle')
    assert len(dataset) > 0, "Dataset should not be empty"

    # Check sample structure
    sample = dataset[0]
    assert 'text' in sample
    assert 'source' in sample
    assert isinstance(sample['text'], str)
    assert isinstance(sample['source'], str)

    # Check that sources match expected files
    sources = set(dataset['source'])
    expected_sources = {
        'nicomachean_ethics.txt',
        'politics.txt',
        'poetics.txt'
    }
    # Note: sources in the dataset are filenames
    assert sources.issubset(expected_sources) or expected_sources.issubset(sources), f"Sources mismatch: {sources}"

def test_aristotle_content():
    dataset = load_dataset('aristotle')

    # Search for key Aristotelian terms to verify content
    # Since the dataset is large, we check a concatenation of some records
    text = " ".join(dataset[:100]['text'])
    keywords = ["virtue", "mean", "political", "animal", "happiness", "state", "tragedy", "imitation"]

    # We expect to find at least some of these
    found_keywords = [kw for kw in keywords if kw.lower() in text.lower()]
    assert len(found_keywords) > 0, f"Expected to find Aristotelian keywords, but found: {found_keywords}"

def test_aristotle_metadata():
    manager = PersonalityManager()
    metadata = manager.get_metadata('aristotle')

    assert metadata['name'] == 'Aristotle'
    assert 'system_prompt' in metadata
    assert 'Golden Mean' in metadata['system_prompt']
    assert len(metadata['sources']) == 3
