from socials_data import load_dataset
import pytest

def test_ludwig_wittgenstein_loading():
    ds = load_dataset("ludwig_wittgenstein")
    assert len(ds) > 0
    all_text = " ".join([item["text"] for item in ds])
    # Check for famous lines
    assert "Tractatus Logico-Philosophicus" in all_text or "Whereof one cannot speak" in all_text
    print("Wittgenstein loaded and verified.")
