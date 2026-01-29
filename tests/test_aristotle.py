from socials_data.core.loader import load_dataset

def test_load_aristotle_dataset():
    """Test that the Aristotle dataset loads correctly."""
    dataset = load_dataset("aristotle")
    assert len(dataset) > 0

    # Check for some known text
    found_ethics = False
    found_politics = False
    found_metaphysics = False

    for item in dataset:
        text = item["text"]
        if "Every art and every inquiry" in text:
            found_ethics = True
        if "political animal" in text:
            found_politics = True
        if "desire to know" in text:
            found_metaphysics = True

    assert found_ethics
    assert found_politics
    assert found_metaphysics
