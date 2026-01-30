from socials_data import load_dataset
import pytest

def test_diogenes_data():
    ds = load_dataset("diogenes_of_sinope")
    assert len(ds) > 0

    all_text = " ".join([item["text"] for item in ds])

    assert "Stand out of my sunlight" in all_text
    assert "featherless biped" in all_text
    # "kneading dough" is in the first anecdote
    assert "kneading dough" in all_text

if __name__ == "__main__":
    test_diogenes_data()
