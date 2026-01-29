from bs4 import BeautifulSoup
import os
import re

def extract_text():
    raw_path = "socials_data/personalities/ludwig_wittgenstein/raw/tlp.html"
    output_path = "socials_data/personalities/ludwig_wittgenstein/raw/tractatus.txt"

    if not os.path.exists(raw_path):
        print(f"Error: {raw_path} not found.")
        return

    with open(raw_path, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f, "html.parser")

    with open(output_path, "w", encoding="utf-8") as out:
        # Find all rows that look like proposition rows
        rows = soup.find_all("tr")

        for row in rows:
            pnum_tag = row.find("td", class_="pnum")
            pmc_tag = row.find("td", class_="pmc")

            if pnum_tag and pmc_tag:
                pnum = pnum_tag.get_text(strip=True).rstrip("*") # Remove footnote marker

                # Use separator to avoid merging words, then normalize whitespace
                text = pmc_tag.get_text(separator=" ", strip=True)
                # Collapse multiple spaces into one
                text = re.sub(r'\s+', ' ', text)

                if text:
                    out.write(f"{pnum} {text}\n")

    print(f"Extracted text to {output_path}")

if __name__ == "__main__":
    extract_text()
