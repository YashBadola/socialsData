import requests
from bs4 import BeautifulSoup
import os
import time

OUTPUT_FILE = "socials_data/personalities/seneca/raw/letters_to_lucilius.txt"
HEADERS = {
    'User-Agent': 'SocialsDataBot/1.0 (https://github.com/myuser/socials-data; myemail@example.com)'
}

def fetch_letter(letter_num):
    url = f"https://en.wikisource.org/wiki/Moral_letters_to_Lucilius/Letter_{letter_num}"
    print(f"Fetching Letter {letter_num}...")
    try:
        response = requests.get(url, headers=HEADERS)
        if response.status_code != 200:
            print(f"Failed to fetch {url}: {response.status_code}")
            return None

        soup = BeautifulSoup(response.content, 'html.parser')
        content_div = soup.find(id='mw-content-text')

        if not content_div:
            print(f"Content not found for Letter {letter_num}")
            return None

        # Extract text from paragraphs.
        # We might want to be more specific to avoid footer links, but basic <p> extraction usually works well for Wikisource texts.
        text = []
        for p in content_div.find_all('p'):
            t = p.get_text().strip()
            if t:
                text.append(t)

        return "\n\n".join(text)

    except Exception as e:
        print(f"Error fetching letter {letter_num}: {e}")
        return None

def main():
    # clear file
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write("")

    for i in range(1, 21): # Fetch first 20 letters
        letter_text = fetch_letter(i)
        if letter_text:
            with open(OUTPUT_FILE, 'a', encoding='utf-8') as f:
                f.write(f"\n\n--- Letter {i} ---\n\n")
                f.write(letter_text)
            print(f"Saved Letter {i}")
        time.sleep(1) # Be polite

if __name__ == "__main__":
    main()
