import pytest
from socials_data import load_dataset

def test_load_rene_descartes_dataset():
    """Test that the Rene Descartes dataset can be loaded and contains valid data."""
    dataset = load_dataset("rene_descartes")

    # Check if dataset is not empty
    assert len(dataset) > 0, "Dataset should not be empty"

    # Check the structure of the first item
    first_item = dataset[0]
    assert "text" in first_item, "Item should contain 'text' field"
    assert "source" in first_item, "Item should contain 'source' field"

    # Check sources
    sources = set(item["source"] for item in dataset)
    expected_sources = {"discourse_method.txt", "meditations.txt"}

    # We expect these sources to be present
    assert expected_sources.issubset(sources), f"Missing sources: {expected_sources - sources}"

    # Specific keywords we expect in Descartes' text
    keywords = ["COGITO ERGO SUM", "method", "God", "mind", "doubt"]
    found_keywords = False

    # Concatenate all text to search
    all_text = " ".join([item["text"] for item in dataset])

    for keyword in keywords:
        if keyword in all_text:
            found_keywords = True
            break # Found at least one

    assert found_keywords, "Did not find expected keywords in the dataset"

if __name__ == "__main__":
    test_load_rene_descartes_dataset()
