from socials_data import load_dataset
import pytest

def test_aristotle():
    ds = load_dataset("aristotle")
    assert len(ds) > 0
    all_text = " ".join([item["text"] for item in ds])

    # Check for text from Nicomachean Ethics
    assert "Nicomachean Ethics" in all_text or "The Ethics of Aristotle" in all_text

    # Check for text from Politics
    assert "Politics" in all_text or "course of virtue" in all_text

    print("Aristotle test passed!")

if __name__ == "__main__":
    test_aristotle()
