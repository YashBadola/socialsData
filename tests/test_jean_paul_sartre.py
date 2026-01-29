from socials_data import load_dataset
import pytest

def test_jean_paul_sartre_load():
    ds = load_dataset("jean_paul_sartre")
    assert len(ds) >= 4

    all_text = " ".join([item["text"] for item in ds])

    # Check for key phrases from the content I added
    assert "Man is nothing else but that which he makes of himself" in all_text
    assert "Hell is—other people" in all_text
    assert "The root of the chestnut tree" in all_text
    assert "waiter in the cafe" in all_text

if __name__ == "__main__":
    test_jean_paul_sartre_load()
