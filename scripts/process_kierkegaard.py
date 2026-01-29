import json
import re
from pathlib import Path

class KierkegaardProcessor:
    def __init__(self, base_dir):
        self.base_dir = Path(base_dir)
        self.raw_dir = self.base_dir / "raw"
        self.processed_dir = self.base_dir / "processed"
        self.metadata_path = self.base_dir / "metadata.json"

        self.processed_dir.mkdir(parents=True, exist_ok=True)

        self.metadata = self.load_metadata()
        self.knowledge_graph = self.metadata.get("knowledge_graph", {})
        self.concepts = self.knowledge_graph.get("concepts", [])
        self.relations = self.knowledge_graph.get("relations", [])

    def load_metadata(self):
        if not self.metadata_path.exists():
            print(f"Metadata not found at {self.metadata_path}")
            return {}
        with open(self.metadata_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def read_files(self):
        files_content = {}
        for file_path in self.raw_dir.glob("*.txt"):
            with open(file_path, 'r', encoding='utf-8') as f:
                files_content[file_path.name] = f.read()
        return files_content

    def chunk_text(self, text):
        # Simple chunking by paragraph (double newline)
        paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
        return paragraphs

    def find_concepts(self, text):
        found_concepts = []
        for concept in self.concepts:
            if concept['name'].lower() in text.lower():
                found_concepts.append(concept['name'])

        for relation in self.relations:
             if relation['entity'].lower() in text.lower():
                found_concepts.append(relation['entity'])

        return found_concepts

    def process(self):
        print(f"Processing data in {self.base_dir}...")
        raw_data = self.read_files()

        data_jsonl_output = []
        enriched_db_output = {
            "metadata": self.metadata,
            "chunks": []
        }

        for source, text in raw_data.items():
            chunks = self.chunk_text(text)
            for idx, chunk in enumerate(chunks):
                # Standard Output
                data_jsonl_output.append({
                    "text": chunk,
                    "source": source
                })

                # Enriched Output
                found_concepts = self.find_concepts(chunk)
                enriched_db_output["chunks"].append({
                    "id": f"{source}_{idx}",
                    "text": chunk,
                    "source": source,
                    "tags": found_concepts
                })

        # Write data.jsonl
        jsonl_path = self.processed_dir / "data.jsonl"
        with open(jsonl_path, 'w', encoding='utf-8') as f:
            for item in data_jsonl_output:
                f.write(json.dumps(item) + "\n")
        print(f"Wrote {len(data_jsonl_output)} chunks to {jsonl_path}")

        # Write enriched_db.json
        enriched_path = self.processed_dir / "enriched_db.json"
        with open(enriched_path, 'w', encoding='utf-8') as f:
            json.dump(enriched_db_output, f, indent=2)
        print(f"Wrote enriched database to {enriched_path}")

if __name__ == "__main__":
    import sys

    # Allow running from root or scripts dir
    # Default to assuming script is run from root
    target_dir = "socials_data/personalities/soren_kierkegaard"

    processor = KierkegaardProcessor(target_dir)
    processor.process()
