from pathlib import Path
import json

import requests

from app.config import RAW_DATA_DIR

def download_json(url: str, destination_filename: str) -> Path:
    """Download JSON data from a URL and save it to the raw data folder."""
    destination_path = RAW_DATA_DIR / destination_filename

    print(f"Downloading: {url}")

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()

    with destination_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)

    print(f"Saved file: {destination_path}")

    return destination_path

def load_downloaded_json(file_path: Path) -> dict | list:
    """Load a downloaded JSON file from disk."""
    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)
    