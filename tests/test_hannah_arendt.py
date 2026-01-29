import pytest
from socials_data.core.loader import load_dataset

def test_load_hannah_arendt_dataset():
    """Test that the Hannah Arendt dataset can be loaded and contains valid data."""
    dataset = load_dataset("hannah_arendt")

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
    assert first_item["source"] == "concepts.txt"

    # Specific keywords we expect in Arendt's text
    keywords = ["natality", "public realm", "labor", "work", "action", "totalitarianism"]
    found_keywords = False

    text_lower = text.lower()
    for keyword in keywords:
        if keyword in text_lower:
            found_keywords = True
            break

    assert found_keywords, "Did not find expected keywords in the dataset"

if __name__ == "__main__":
    test_load_hannah_arendt_dataset()
