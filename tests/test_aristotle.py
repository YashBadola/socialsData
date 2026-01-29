import pytest
from socials_data import load_dataset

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

    # Check that source is correct
    assert first_item["source"] == "aristotle_quotes.txt"

    # Specific keywords we expect in Aristotle's text
    keywords = ["Excellence", "political animal", "wisdom", "habit"]
    found_keywords = False

    # Since there is only one item in my simulated dataset
    for keyword in keywords:
        if keyword in text:
            found_keywords = True
            break

    assert found_keywords, "Did not find expected keywords in the dataset"

if __name__ == "__main__":
    test_load_aristotle_dataset()
