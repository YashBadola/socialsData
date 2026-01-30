import urllib.request
import os

url = "https://www.gutenberg.org/cache/epub/60333/pg60333.txt"
output_path = "socials_data/personalities/soren_kierkegaard/raw/selections.txt"

print(f"Downloading from {url}...")
with urllib.request.urlopen(url) as response:
    data = response.read().decode('utf-8')

print(f"Downloaded {len(data)} characters.")

start_marker = "*** START OF THE PROJECT GUTENBERG EBOOK"
end_marker = "*** END OF THE PROJECT GUTENBERG EBOOK"

start_idx = data.find(start_marker)
end_idx = data.find(end_marker)

if start_idx != -1 and end_idx != -1:
    # Adjust start index to skip the marker line
    start_idx = data.find("\n", start_idx) + 1
    content = data[start_idx:end_idx].strip()
    print(f"Extracted content length: {len(content)}")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Saved to {output_path}")
else:
    print("Markers not found! Saving full content.")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(data)
