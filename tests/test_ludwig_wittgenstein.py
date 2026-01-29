from socials_data import load_dataset
import pytest

def test_ludwig_wittgenstein_load():
    ds = load_dataset("ludwig_wittgenstein")
    assert len(ds) > 0
    all_text = " ".join([item["text"] for item in ds])
    assert "Tractatus Logico-Philosophicus" in all_text
    assert "The world is all that is the case." in all_text
