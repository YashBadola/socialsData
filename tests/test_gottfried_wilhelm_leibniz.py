from socials_data import load_dataset
import pytest

def test_load_leibniz():
    """Test loading the Gottfried Wilhelm Leibniz dataset."""
    dataset = load_dataset("gottfried_wilhelm_leibniz")

    # Check if dataset is not empty
    assert len(dataset) > 0, "Dataset should not be empty"

    # Combine all text to search for key phrases
    all_text = " ".join([item["text"] for item in dataset])

    # Assertions for key concepts
    assert "Monad" in all_text
    assert "simple substance" in all_text
    assert "pre-established harmony" in all_text
    assert "sufficient reason" in all_text
    assert "best that wisdom makes known to God" in all_text or "best of all possible worlds" in all_text

if __name__ == "__main__":
    test_load_leibniz()
