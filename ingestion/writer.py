# writer.py

import json
import os


def load_existing_ids(file_path):
    """
    Load already written case IDs to avoid duplicates.
    """
    seen = set()

    if not os.path.exists(file_path):
        return seen

    with open(file_path, "r") as f:
        for line in f:
            try:
                record = json.loads(line)
                seen.add(record["id"])
            except:
                continue

    return seen


def append_record(file_path, record):
    """
    Append a single record to JSONL file.
    """
    with open(file_path, "a") as f:
        f.write(json.dumps(record) + "\n")