from socials_data import load_dataset
import pytest

def test_soren_kierkegaard_dataset():
    """Test that the Soren Kierkegaard dataset loads correctly and contains expected content."""
    dataset = load_dataset("soren_kierkegaard")

    assert len(dataset) == 3

    all_text = " ".join([item["text"] for item in dataset])

    # Check for key phrases from our raw data
    assert "Sickness Unto Death is Despair" in all_text
    assert "Teleological Suspension of the Ethical" in all_text
    assert "What is a poet?" in all_text
    assert "brazen bull" in all_text

if __name__ == "__main__":
    test_soren_kierkegaard_dataset()
