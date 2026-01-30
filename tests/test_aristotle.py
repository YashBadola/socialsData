from socials_data import load_dataset
import pytest

def test_aristotle_dataset():
    dataset = load_dataset("aristotle")
    assert len(dataset) > 0
    first_item = dataset[0]
    assert "text" in first_item
    assert len(first_item["text"]) > 0
    print("Aristotle dataset test passed!")

if __name__ == "__main__":
    test_aristotle_dataset()
