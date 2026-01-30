import requests
import re
import os

BOOKS = [
    {"title": "Nicomachean Ethics", "id": "8438"},
    {"title": "Politics", "id": "6762"},
    {"title": "Poetics", "id": "1974"}
]

OUTPUT_DIR = "socials_data/personalities/aristotle/raw"

def clean_text(text, title):
    # Regex to find start and end of Project Gutenberg books
    # Added simpler patterns as fallbacks
    start_patterns = [
        r"\*\*\* START OF THE PROJECT GUTENBERG EBOOK .*? \*\*\*",
        r"\*\*\* START OF THIS PROJECT GUTENBERG EBOOK .*? \*\*\*"
    ]
    end_patterns = [
        r"\*\*\* END OF THE PROJECT GUTENBERG EBOOK .*? \*\*\*",
        r"\*\*\* END OF THIS PROJECT GUTENBERG EBOOK .*? \*\*\*"
    ]

    start_idx = 0
    end_idx = len(text)

    for pattern in start_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            print(f"[{title}] Found start marker: {match.group(0)}")
            start_idx = match.end()
            break
    else:
        print(f"[{title}] Warning: No start marker found.")

    for pattern in end_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            print(f"[{title}] Found end marker: {match.group(0)}")
            end_idx = match.start()
            break
    else:
        print(f"[{title}] Warning: No end marker found.")

    return text[start_idx:end_idx].strip()

def download_book(book):
    print(f"Downloading {book['title']}...")

    # Try different URL patterns
    urls = [
        f"https://www.gutenberg.org/files/{book['id']}/{book['id']}-0.txt",
        f"https://www.gutenberg.org/cache/epub/{book['id']}/pg{book['id']}.txt",
        f"https://www.gutenberg.org/files/{book['id']}/{book['id']}.txt"
    ]

    content = None

    for url in urls:
        try:
            print(f"Trying {url}...")
            response = requests.get(url)
            if response.status_code == 200:
                response.encoding = 'utf-8' # Force utf-8
                content = response.text
                break
        except Exception as e:
            print(f"Error fetching {url}: {e}")

    if not content:
        print(f"Failed to download {book['title']}")
        return

    cleaned_content = clean_text(content, book['title'])

    filename = book['title'].lower().replace(" ", "_") + ".txt"
    filepath = os.path.join(OUTPUT_DIR, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(cleaned_content)

    print(f"Saved to {filepath}")

if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for book in BOOKS:
        download_book(book)
