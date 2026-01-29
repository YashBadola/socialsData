from socials_data import load_dataset
import pytest

def test_kierkegaard_dataset():
    ds = load_dataset("soren_kierkegaard")
    assert len(ds) > 0
    text = " ".join([item["text"] for item in ds])
    assert "Kierkegaard" in text or "Abraham" in text or "Fear and Trembling" in text or "soren" in text.lower()
