from socials_data import load_dataset
import pytest

def test_rene_descartes_dataset():
    # Load the dataset
    ds = load_dataset("rene_descartes")

    # Check if we have data
    assert len(ds) > 0

    # Join all text to search for keywords
    all_text = " ".join([item["text"] for item in ds])

    # Verify key phrases from Discourse on the Method
    assert "COGITO ERGO SUM" in all_text or "I think, therefore I am" in all_text
    # The title might be in caps
    assert "DISCOURSE ON THE METHOD" in all_text or "Discourse on the Method" in all_text
    assert "reason" in all_text.lower()

if __name__ == "__main__":
    test_rene_descartes_dataset()
