import re
import json
import os

def process_tractatus():
    raw_path = "socials_data/personalities/ludwig_wittgenstein/raw/tractatus.txt"
    processed_dir = "socials_data/personalities/ludwig_wittgenstein/processed"
    output_path = os.path.join(processed_dir, "data.jsonl")

    with open(raw_path, "r", encoding="utf-8") as f:
        text = f.read()

    # Split by proposition numbers (e.g. 1, 1.1, 2.0122)
    # Regex looks for a newline followed by a number, potentially decimal points, and a space/tab
    # We use lookahead to split but keep the delimiter? No, split usually consumes.
    # Let's iterate through lines and build propositions.

    propositions = []
    current_prop = []
    current_num = None

    lines = text.split('\n')

    # Simple state machine
    for line in lines:
        line = line.strip()
        if not line:
            continue

        # Match start of a proposition
        match = re.match(r'^(\d+(\.\d+)*)\s+(.*)', line)
        if match:
            # If we were building a proposition, save it
            if current_num:
                propositions.append({
                    "text": f"{current_num} {' '.join(current_prop)}",
                    "id": current_num,
                    "source": "tractatus.txt"
                })

            # Start new proposition
            current_num = match.group(1)
            content = match.group(3)
            current_prop = [content]
        else:
            # Continuation of previous proposition or front matter
            if current_num:
                current_prop.append(line)
            else:
                # This is likely preface or intro text. We can treat it as a chunk too if we want.
                # For now let's skip it or add it as "intro".
                pass

    # Add the last one
    if current_num:
         propositions.append({
            "text": f"{current_num} {' '.join(current_prop)}",
            "id": current_num,
            "source": "tractatus.txt"
        })

    # Write to JSONL
    os.makedirs(processed_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        for prop in propositions:
            # The standard schema expects "text" and "source". "id" is extra but nice.
            record = {
                "text": prop["text"],
                "source": prop["source"],
                "metadata": {"proposition_id": prop["id"]}
            }
            f.write(json.dumps(record) + "\n")

    print(f"Processed {len(propositions)} propositions.")

if __name__ == "__main__":
    process_tractatus()
