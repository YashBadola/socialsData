from socials_data import load_dataset
import pytest

def test_aristotle():
    ds = load_dataset("aristotle")
    assert len(ds) > 0
    all_text = " ".join([item["text"] for item in ds])
    # Check for some key phrases from the Nicomachean Ethics
    assert "Nicomachean Ethics" in all_text
    assert "Every art" in all_text
