import pytest
import os
import json
from socials_data.core.loader import load_dataset

class TestAristotle:
    def test_load_dataset_works(self):
        """Test that the dataset can be loaded successfully."""
        dataset = load_dataset("aristotle")
        assert len(dataset) > 0

    def test_dataset_content(self):
        """Test that the dataset contains expected content."""
        dataset = load_dataset("aristotle")

        # Check first item structure
        item = dataset[0]
        assert "text" in item
        assert "source" in item

        # Check that we have content from different source files
        sources = set(dataset["source"])
        expected_sources = {
            "nicomachean_ethics.txt",
            "politics.txt",
            "metaphysics.txt"
        }

        # We should have all of them since we just added them
        assert sources == expected_sources

        # Check for specific text content
        all_text = " ".join(dataset["text"])
        assert "All men by nature desire to know" in all_text
        assert "Every state is a community of some kind" in all_text

    def test_metadata_structure(self):
        """Test that the metadata is valid."""
        metadata_path = "socials_data/personalities/aristotle/metadata.json"

        with open(metadata_path, 'r') as f:
            data = json.load(f)

        assert data["id"] == "aristotle"
        assert data["name"] == "Aristotle"
        assert "system_prompt" in data
        assert len(data["sources"]) == 3
