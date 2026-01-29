import os
import json
import re

def main():
    input_path = "socials_data/personalities/aristotle/raw/nicomachean_ethics.txt"
    output_path = "socials_data/personalities/aristotle/processed/data.jsonl"

    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove Gutenberg header and footer
    start_marker = "*** START OF THE PROJECT GUTENBERG EBOOK THE ETHICS OF ARISTOTLE ***"
    end_marker = "*** END OF THE PROJECT GUTENBERG EBOOK THE ETHICS OF ARISTOTLE ***"

    if start_marker in content:
        content = content.split(start_marker)[1]
    if end_marker in content:
        content = content.split(end_marker)[0]

    # Clean up some extra whitespace and license info if any remains at the top
    # The start marker usually leaves some whitespace
    content = content.strip()

    # Simple paragraph splitting
    # We want to group paragraphs to have substantial chunks, but not too big.
    # Let's split by double newlines to get paragraphs.
    paragraphs = re.split(r'\n\s*\n', content)

    # Filter out empty paragraphs or very short ones (like titles or page numbers might be)
    paragraphs = [p.strip() for p in paragraphs if p.strip()]

    # We can group them if they are too short, but for now let's just write them as is
    # provided they have some length.

    with open(output_path, 'w', encoding='utf-8') as f:
        for p in paragraphs:
            # removing newlines within the paragraph to make it a single line string
            clean_text = p.replace('\n', ' ')
            if len(clean_text) > 50: # Skip very short lines like Chapter titles for now, or keep them?
                # Let's keep them if they look like sentences, but maybe skipping titles is safer for "personality" text.
                # However, titles like "BOOK I" are part of the structure.
                # Let's just dump everything that is not empty.
                json_line = json.dumps({"text": clean_text})
                f.write(json_line + "\n")

    print(f"Processed {len(paragraphs)} paragraphs to {output_path}")

if __name__ == "__main__":
    main()
