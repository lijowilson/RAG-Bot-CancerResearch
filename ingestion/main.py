# main.py

import time
from config import (
    BATCH_SIZE,
    OUTPUT_FILE,
    SLEEP_BETWEEN_BATCHES,
    FIELDS
)
from api_client import fetch_with_retry, get_total_count
from checkpoint import load_checkpoint, save_checkpoint
from formatter import format_case
from writer import load_existing_ids, append_record


def main():
    checkpoint = load_checkpoint()
    offset = checkpoint["offset"]

    total = get_total_count()

    print(f"Total cases: {total}")
    print(f"Resuming from offset: {offset}")

    seen_ids = load_existing_ids(OUTPUT_FILE)

    while offset < total:
        print(f"Fetching {offset} → {offset + BATCH_SIZE}")

        params = {
            "fields": ",".join(FIELDS),
            "format": "JSON",
            "size": BATCH_SIZE,
            "from": offset
        }

        data = fetch_with_retry(params)
        cases = data["data"]["hits"]

        if not cases:
            break

        for case in cases:
            case_id = case.get("case_id")

            if case_id in seen_ids:
                continue

            doc = format_case(case)

            record = {
                "id": case_id,
                "text": doc
            }

            append_record(OUTPUT_FILE, record)
            seen_ids.add(case_id)

        offset += BATCH_SIZE
        save_checkpoint(offset)

        print(f"Progress: {offset}/{total}")

        time.sleep(SLEEP_BETWEEN_BATCHES)

    print("Download complete!")


if __name__ == "__main__":
    main()