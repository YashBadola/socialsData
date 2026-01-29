from socials_data import load_dataset
import pytest

def test_aristotle():
    # Verify we can load the data we just created
    ds = load_dataset("aristotle")

    # Check if we have data
    assert len(ds) > 0

    # Check if content exists in any of the items.
    all_text = " ".join([item["text"] for item in ds])

    # Check for some key phrases from Nicomachean Ethics
    assert "Nicomachean Ethics" in all_text or "Ethics" in all_text
    assert "Aristotle" in all_text
    assert "happiness" in all_text.lower()
    assert "virtue" in all_text.lower()

    print("Aristotle test passed!")

if __name__ == "__main__":
    test_aristotle()
