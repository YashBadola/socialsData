from socials_data import load_dataset
import pytest

def test_load_aristotle_dataset():
    """Test that the Aristotle dataset can be loaded and contains valid data."""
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
    expected_sources = {"nicomachean_ethics.txt", "politics.txt", "metaphysics.txt"}

    # We expect all sources to be present since we processed all of them
    assert sources == expected_sources, f"Found unexpected sources: {sources}"

    # Specific keywords we expect in Aristotle's text
    keywords = ["political animal", "Golden Mean", "virtue", "happiness", "Metaphysics"]

    # Just checking for some keywords across the dataset
    all_text = " ".join([item["text"] for item in dataset])

    # 'political animal' is in politics.txt
    assert "political animal" in all_text

    # 'happiness' is in ethics
    assert "Happiness" in all_text

    # 'desire to know' in metaphysics
    assert "desire to know" in all_text

if __name__ == "__main__":
    test_load_aristotle_dataset()
