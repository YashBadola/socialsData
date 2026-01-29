from socials_data import load_dataset
import pytest

def test_aristotle_dataset():
    # Load the dataset for Aristotle
    dataset = load_dataset("aristotle")

    # Check if we have data
    assert len(dataset) > 0, "Dataset should not be empty"

    # Check if the content resembles Aristotle's works
    # We combine all text to search for keywords
    all_text = " ".join([item["text"] for item in dataset])

    # Keywords likely to appear in Ethics or Politics
    keywords = ["virtue", "happiness", "state", "political", "good"]

    for keyword in keywords:
        assert keyword in all_text.lower(), f"Keyword '{keyword}' not found in dataset"

    print("Aristotle dataset verification passed!")

if __name__ == "__main__":
    test_aristotle_dataset()
