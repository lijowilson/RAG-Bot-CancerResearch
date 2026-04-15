# config.py

GDC_API_URL = "https://api.gdc.cancer.gov/cases"

# Pagination
BATCH_SIZE = 500

# Retry settings
MAX_RETRIES = 5
REQUEST_TIMEOUT = 30

# Output files
OUTPUT_FILE = "./resources/tcga_full_rag.jsonl"
CHECKPOINT_FILE = "./resources/checkpoint_file.json"

# Sleep to avoid rate limiting
SLEEP_BETWEEN_BATCHES = 0.5

# Fields to fetch from GDC
FIELDS = [
    "case_id",
    "primary_site",
    "disease_type",
    "diagnoses.primary_diagnosis",
    "diagnoses.tumor_stage",
    "diagnoses.age_at_diagnosis",
    "diagnoses.vital_status",
    "demographic.gender",
    "demographic.race",
    "demographic.ethnicity",
    "exposures.alcohol_history",
    "exposures.tobacco_smoking_status",
    "samples.sample_type",
    "samples.tissue_type"
]