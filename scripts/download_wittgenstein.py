import requests
import re
import html
from pathlib import Path

def download_and_extract():
    url = "https://people.umass.edu/klement/tlp/tlp.html"
    print(f"Downloading from {url}...")
    response = requests.get(url)
    response.raise_for_status()
    html_content = response.text

    print("Extracting Ogden translation...")

    # Find all table rows
    rows = re.findall(r'<tr[^>]*>(.*?)</tr>', html_content, re.DOTALL)

    extracted_propositions = []

    for row in rows:
        # Check if this row has ogd content
        if 'class="ogd"' not in row:
            continue

        # Extract number
        # Number is in <td class="pnum" ...>NUMBER</td>
        num_match = re.search(r'<td class="pnum"[^>]*>(.*?)</td>', row, re.DOTALL)
        number = ""
        if num_match:
            number = re.sub(r'<[^>]+>', '', num_match.group(1)).strip()

        # Extract Ogden text
        ogd_match = re.search(r'<td class="ogd">(.*?)</td>', row, re.DOTALL)
        if ogd_match:
            text = ogd_match.group(1)
            # Strip HTML tags
            text = re.sub(r'<[^>]+>', '', text)
            # Decode entities
            text = html.unescape(text)
            # Normalize whitespace
            text = " ".join(text.split())

            if text:
                if number:
                    full_entry = f"{number} {text}"
                else:
                    full_entry = text
                extracted_propositions.append(full_entry)

    print(f"Found {len(extracted_propositions)} segments.")

    full_text = "\n\n".join(extracted_propositions)

    output_path = Path("socials_data/personalities/ludwig_wittgenstein/raw/tractatus.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(full_text)

    print(f"Saved to {output_path}")

if __name__ == "__main__":
    download_and_extract()
