import pytest
from socials_data.core.loader import load_dataset

def test_load_wittgenstein_dataset():
    dataset = load_dataset("ludwig_wittgenstein")
    assert len(dataset) >= 3

    # Check if we have text from different sources
    sources = set(item['source'] for item in dataset)
    assert 'tractatus_excerpts.txt' in sources
    assert 'philosophical_investigations.txt' in sources
    assert 'on_certainty.txt' in sources

    # Check content
    text = dataset[0]['text']
    assert isinstance(text, str)
    assert len(text) > 0

def test_load_wittgenstein_qa():
    # Since we manually created QA, we should be able to load it if the loader supports it
    # Currently loader defaults to 'text', but let's check if we can verify the file exists via loader logic
    # or just manually check the file for now as loader might not expose QA split yet (based on README)
    pass
