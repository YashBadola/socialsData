import pytest
from socials_data.core.manager import PersonalityManager
import os
import json

def test_immanuel_kant_exists():
    manager = PersonalityManager()
    personalities = manager.list_personalities()
    assert "immanuel_kant" in personalities

def test_immanuel_kant_metadata():
    manager = PersonalityManager()
    metadata = manager.get_metadata("immanuel_kant")
    assert metadata["name"] == "Immanuel Kant"
    assert metadata["id"] == "immanuel_kant"
    assert "Critique of Pure Reason" in [s["title"] for s in metadata["sources"]]

def test_immanuel_kant_data_loaded():
    from socials_data import load_dataset
    dataset = load_dataset("immanuel_kant")
    assert len(dataset) > 0

    # Check for keywords from "Critique of Pure Reason"
    texts = [entry["text"] for entry in dataset]
    assert any("Human reason has this peculiar fate" in t for t in texts)
    assert any("Act only according to that maxim" in t for t in texts)
