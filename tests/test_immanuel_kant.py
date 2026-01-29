from socials_data import load_dataset
import pytest

def test_immanuel_kant_load():
    """Test that the Immanuel Kant dataset loads correctly and contains expected text."""
    dataset = load_dataset("immanuel_kant")
    assert len(dataset) > 0

    # Check for some known text from the excerpts we added
    all_text = " ".join([item["text"] for item in dataset])
    assert "starry heavens above me" in all_text
    assert "universal law" in all_text
    assert "Sapere aude" in all_text

if __name__ == "__main__":
    test_immanuel_kant_load()
