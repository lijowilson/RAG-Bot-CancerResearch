# Ingestion

Fetches cancer case data from the [GDC (Genomic Data Commons) API](https://api.gdc.cancer.gov/cases) and saves it as a JSONL file ready for vector embedding.

---

## What It Does

- Connects to the GDC public API and paginates through all available TCGA cancer cases
- Extracts structured fields: diagnosis, demographics, tumor stage, risk factors, and sample info
- Formats each case into a human-readable text document suitable for RAG
- Saves results to a `.jsonl` file (one record per line)
- Supports **resumable downloads** via a checkpoint file — safe to stop and restart

---

## Folder Structure

```
ingestion/
├── main.py               # Entry point — orchestrates the full ingestion pipeline
├── api_client.py         # GDC API calls with retry and exponential backoff
├── formatter.py          # Converts raw case JSON into RAG-friendly text
├── writer.py             # Appends records to JSONL, skips duplicates
├── checkpoint.py         # Saves and loads progress offset
├── config.py             # Configuration (API URL, batch size, fields, paths)
├── requirements.txt      # Python dependencies
└── resources/
    ├── tcga_full_rag.jsonl       # Output: formatted case records
    └── checkpoint_file.json      # Tracks download progress
```

---

## Setup & Usage

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run ingestion
```bash
python main.py
```

Progress is printed to the console:
```
Total cases: 84123
Resuming from offset: 0
Fetching 0 → 500
Progress: 500/84123
...
Download complete!
```

If interrupted, simply re-run `python main.py` — it will resume from the last saved checkpoint.

---

## Configuration

Edit `config.py` to adjust behaviour:

| Setting | Default | Description |
|---|---|---|
| `GDC_API_URL` | GDC cases endpoint | Source API URL |
| `BATCH_SIZE` | `500` | Records fetched per API call |
| `MAX_RETRIES` | `5` | Retry attempts on failure |
| `SLEEP_BETWEEN_BATCHES` | `0.5s` | Delay to avoid rate limiting |
| `OUTPUT_FILE` | `resources/tcga_full_rag.jsonl` | Output file path |
| `CHECKPOINT_FILE` | `resources/checkpoint_file.json` | Checkpoint file path |

---

## Output Format

Each line in `tcga_full_rag.jsonl` is a JSON object:

```json
{
  "id": "abc123-...",
  "text": "Patient Summary:\nPatient ID: abc123-...\nCancer Type: ...\n..."
}
```

---

## Fields Extracted

Each case record includes: `case_id`, `primary_site`, `disease_type`, diagnosis details (stage, age, vital status), demographics (gender, race, ethnicity), risk factors (smoking, alcohol), and sample type/tissue.

---

## Dependencies

| Package | Version |
|---|---|
| `requests` | 2.31.0 |
| `tqdm` | 4.66.1 |
| `python-dotenv` | 1.0.1 |
