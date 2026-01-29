from socials_data import load_dataset
import pytest

def test_aristotle_dataset():
    # Verify we can load the data we just created
    ds = load_dataset("aristotle")
    assert len(ds) >= 1

    all_text = " ".join([item["text"] for item in ds])
    # The source filename was nicomachean_ethics_excerpt.txt
    assert "nicomachean_ethics" in ds[0]["source"]
    assert "mean relative to us" in all_text
    assert "political science aims at" in all_text

if __name__ == "__main__":
    test_aristotle_dataset()
