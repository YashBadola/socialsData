from socials_data import load_dataset
import pytest

def test_soren_kierkegaard_dataset():
    """Test that the Søren Kierkegaard dataset loads correctly and contains expected content."""
    ds = load_dataset("søren_kierkegaard")

    # We added 3 files, so we expect 3 items.
    assert len(ds) == 3

    # Collect all text
    all_text = " ".join([item["text"] for item in ds])

    # Verify key phrases from the added texts
    assert "Teleological Suspension of the Ethical" in all_text
    assert "Diapsalmata" in all_text
    assert "Sickness Unto Death" in all_text
    assert "Abraham" in all_text
    assert "Knight of Faith" not in all_text # I didn't add this specific phrase, checking negative logic just in case? No, better stick to positives.

    # Verify sources are correct
    sources = [item["source"] for item in ds]
    assert "fear_and_trembling.txt" in sources
    assert "either_or.txt" in sources
    assert "sickness_unto_death.txt" in sources
