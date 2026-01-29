import pytest
import os
import json
from socials_data.core.loader import load_dataset

class TestLudwigWittgenstein:
    def test_load_dataset_works(self):
        """Test that the dataset can be loaded successfully."""
        dataset = load_dataset("ludwig_wittgenstein")
        assert len(dataset) > 0

    def test_dataset_content(self):
        """Test that the dataset contains expected content."""
        dataset = load_dataset("ludwig_wittgenstein")

        # Check first item structure
        item = dataset[0]
        assert "text" in item
        assert "source" in item

        # Check content
        all_text = " ".join([item["text"] for item in dataset])
        assert "The world is all that is the case" in all_text
        assert "Whereof one cannot speak, thereof one must be silent" in all_text

        sources = set(dataset["source"])
        assert "tractatus_excerpts.txt" in sources

    def test_metadata_structure(self):
        """Test that the metadata is valid."""
        metadata_path = "socials_data/personalities/ludwig_wittgenstein/metadata.json"

        with open(metadata_path, 'r') as f:
            data = json.load(f)

        assert data["id"] == "ludwig_wittgenstein"
        assert data["name"] == "Ludwig Wittgenstein"
        assert "system_prompt" in data
        assert len(data["sources"]) == 2
