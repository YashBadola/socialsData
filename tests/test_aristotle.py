from socials_data.core.loader import load_dataset
import pytest

def test_aristotle_dataset():
    # Load the dataset
    ds = load_dataset("aristotle")

    # Check if we have data
    assert len(ds) > 0

    # Check content
    text = ds[0]["text"]
    assert "Excellence is never an accident" in text
    assert "political animal" in text
    assert "Excellence, then, is not an act, but a habit" in text

if __name__ == "__main__":
    test_aristotle_dataset()
