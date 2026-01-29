import pytest
from socials_data import load_dataset

def test_ludwig_wittgenstein_data_loading():
    """Test that we can load the Ludwig Wittgenstein dataset."""
    try:
        dataset = load_dataset("ludwig_wittgenstein")
    except FileNotFoundError:
        pytest.fail("Dataset not found. Did you run the processing step?")

    assert len(dataset) == 2

    # Check for content from both files
    texts = [item['text'] for item in dataset]
    sources = [item['source'] for item in dataset]

    assert "tractatus_excerpts.txt" in sources
    assert "investigations_excerpts.txt" in sources

    # Check for specific string
    assert any("The world is everything that is the case" in text for text in texts)
    assert any("fly-bottle" in text for text in texts)
