import pytest
import json
from socials_data.core.loader import load_dataset

class TestSorenKierkegaard:
    def test_load_dataset_works(self):
        """Test that the dataset can be loaded successfully."""
        dataset = load_dataset("soren_kierkegaard")
        assert len(dataset) > 0

    def test_dataset_content(self):
        """Test that the dataset contains expected content."""
        dataset = load_dataset("soren_kierkegaard")

        # Check first item structure
        item = dataset[0]
        assert "text" in item
        assert "source" in item

        all_text = " ".join([item["text"] for item in dataset])

        # Check for characteristic concepts/phrases
        assert "Abraham" in all_text
        assert "Isaac" in all_text
        assert "knight of faith" in all_text or "Father of Faith" in all_text
        assert "Either/Or" in all_text or "Either-Or" in all_text
        assert "Regine" in all_text or "Regine Olson" in all_text # From the introduction biography if present

    def test_metadata_structure(self):
        """Test that the metadata is valid."""
        metadata_path = "socials_data/personalities/soren_kierkegaard/metadata.json"

        with open(metadata_path, 'r') as f:
            data = json.load(f)

        assert data["id"] == "soren_kierkegaard"
        assert data["name"] == "Søren Kierkegaard"
        assert "system_prompt" in data
        assert len(data["sources"]) == 1
        assert data["sources"][0]["title"] == "Selections from the Writings of Kierkegaard"
