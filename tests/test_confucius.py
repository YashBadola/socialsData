from socials_data import load_dataset
import pytest

def test_confucius_dataset():
    """Test that the Confucius dataset loads correctly and contains expected content."""
    ds = load_dataset("confucius")

    # We expect 2 items (Analects and Great Learning)
    assert len(ds) == 2

    all_text = " ".join([item["text"] for item in ds])

    # Check for content from Analects (using a substring that doesn't span lines)
    assert "Is it not pleasant to learn" in all_text

    # Check for content from Great Learning
    assert "What the Great Learning teaches is: to illustrate illustrious virtue" in all_text

if __name__ == "__main__":
    test_confucius_dataset()
