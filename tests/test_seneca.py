import pytest
from socials_data import load_dataset
import os

def test_load_seneca_dataset():
    """Test that the Seneca dataset can be loaded."""
    # Ensure the dataset exists
    assert os.path.exists("socials_data/personalities/seneca/processed/data.jsonl")

    # Load dataset
    dataset = load_dataset("seneca")

    # Check if it has data
    assert len(dataset) > 0

    # Check structure
    assert "text" in dataset[0]

    # Check content roughly
    text = dataset[0]["text"]
    assert "Seneca" in text or "Lucilius" in text or "Stoic" in text or "Time" in text or "God" in text
