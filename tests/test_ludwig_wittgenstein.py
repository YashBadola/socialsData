import pytest
from socials_data.core.loader import load_dataset

def test_load_wittgenstein_dataset():
    """Test that the Ludwig Wittgenstein dataset can be loaded and contains valid data."""
    dataset = load_dataset("ludwig_wittgenstein")

    # Check if dataset is not empty and has many items (propositions)
    assert len(dataset) > 100, f"Dataset should contain many propositions, found {len(dataset)}"

    # Check the structure of the first item
    first_item = dataset[0]
    assert "text" in first_item, "Item should contain 'text' field"
    assert "source" in first_item, "Item should contain 'source' field"

    # Check that text starts with a number (proposition id)
    # 1 The world...
    import re
    assert re.match(r'^\d+(\.\d+)* ', first_item["text"]), "Text should start with a proposition number"

    # Check sources
    sources = set(item["source"] for item in dataset)
    expected_sources = {"tractatus.txt"}

    assert sources.issubset(expected_sources), f"Found unexpected sources: {sources - expected_sources}"

    # Specific keywords we expect in Wittgenstein's text
    keywords = ["world", "logic", "proposition", "fact", "tautology"]
    found_keywords = False
    for item in dataset:
        for keyword in keywords:
            if keyword in item["text"]:
                found_keywords = True
                break
        if found_keywords:
            break

    assert found_keywords, "Did not find expected keywords in the dataset"

if __name__ == "__main__":
    test_load_wittgenstein_dataset()
