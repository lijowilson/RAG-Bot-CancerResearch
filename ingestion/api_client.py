# api_client.py

import requests
import time
from config import GDC_API_URL, MAX_RETRIES, REQUEST_TIMEOUT


def fetch_with_retry(params):
    """
    Fetch data from GDC API with retry and exponential backoff.
    """
    for attempt in range(MAX_RETRIES):
        try:
            response = requests.get(
                GDC_API_URL,
                params=params,
                timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            return response.json()

        except Exception as e:
            wait = 2 ** attempt
            print(f"[Retry {attempt+1}] Waiting {wait}s due to error: {e}")
            time.sleep(wait)

    raise Exception("Max retries exceeded")


def get_total_count():

    """
    Get total number of available cases.
    """
    params = {"size": 0}
    data = fetch_with_retry(params)
    return data["data"]["pagination"]["total"]