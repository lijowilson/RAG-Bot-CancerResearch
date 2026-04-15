#loader.py

import json

def load_jsonl(file_path):
    """
    Load JSONL file generated from ingestion pipeline.
    """
    with open(file_path, "r") as f:
        for line in f:
            yield json.loads(line)