from socials_data import load_dataset
import pytest

def test_soren_kierkegaard_dataset():
    """
    Verifies that the Soren Kierkegaard dataset loads correctly and contains the expected text.
    """
    dataset = load_dataset("soren_kierkegaard")

    # Check that we have at least one entry
    assert len(dataset) >= 1

    # Check content
    text_content = dataset[0]["text"]
    assert "eternal consciousness" in text_content
    assert "sacred bond uniting mankind" in text_content
    assert "despair" in text_content

if __name__ == "__main__":
    test_soren_kierkegaard_dataset()
