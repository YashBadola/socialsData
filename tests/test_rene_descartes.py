import pytest
from socials_data import load_dataset
from socials_data.core.manager import PersonalityManager

def test_rene_descartes_dataset_structure():
    # Test that the dataset can be loaded
    dataset = load_dataset('rené_descartes')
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
        'meditations.txt'
    }
    # Note: sources in the dataset are filenames
    assert sources.issubset(expected_sources) or expected_sources.issubset(sources), f"Sources mismatch: {sources}"

def test_rene_descartes_content():
    dataset = load_dataset('rené_descartes')

    # Search for key Descartes terms
    text = " ".join(dataset[:100]['text'])
    keywords = ["doubt", "wax", "dream", "exist", "senses"]

    found_keywords = [kw for kw in keywords if kw.lower() in text.lower()]
    assert len(found_keywords) > 0, f"Expected to find Descartes keywords, but found: {found_keywords}"

    # Check for famous phrase (translated or original)
    assert "I am, I exist" in text or "cogito" in text.lower()

def test_rene_descartes_metadata():
    manager = PersonalityManager()
    metadata = manager.get_metadata('rené_descartes')

    assert metadata['name'] == 'René Descartes'
    assert 'system_prompt' in metadata
    assert 'Cogito' in metadata['description']
    assert len(metadata['sources']) == 2
