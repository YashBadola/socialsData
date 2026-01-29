from socials_data import load_dataset
import pytest

def test_soren_kierkegaard():
    ds = load_dataset("soren_kierkegaard")
    assert len(ds) == 5

    all_text = " ".join([item["text"] for item in ds])

    # Check for content from each section
    assert "What is a poet?" in all_text
    assert "In Vino Veritas" in all_text or "IN VINO VERITAS" in all_text
    assert "Abraham" in all_text
    assert "Come hither" in all_text
    assert "Plato says somewhere" in all_text

if __name__ == "__main__":
    test_soren_kierkegaard()
