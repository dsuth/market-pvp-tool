import json
from pathlib import Path

from app.db import get_connection
from app.downloader import load_downloaded_json, download_json


def import_items(item_records: list[tuple[int, str]]) -> None:
    """Insert item records into items table."""
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.executemany(
            """
            INSERT OR IGNORE INTO items (type_id, name)
            VALUES (?, ?)
            """,
            item_records,
        )
        connection.commit()

def extract_english_name(name_field: object) -> str | None:
    """
    Extract an English name from a name field.

    Supports either: 
    - plain string: "Tristan"
    - language map: {"en": "Tristan", ...}
    """
    if isinstance(name_field, str):
        return name_field
    
    if isinstance(name_field, dict):
        english_name = name_field.get("en")
        if isinstance(english_name, str):
            return english_name
    return None

def import_regions(region_records: list[tuple[int, str]]) -> None:
    """Insert region records int othe regions table."""
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.executemany(
            """
            INSERT OR IGNORE INTO regions (region_id, name)
            VALUES (?, ?)
            """,
            region_records,
        )
        connection.commit()

def parse_region_detail(data: dict) -> tuple[int, str] | None:
    """
    Parse one region detail object into:
    (region_id, name)
    """
    region_id = data.get("region_id")
    name = extract_english_name(data.get("name"))

    if isinstance(region_id, int) and isinstance(name, str):
        return (region_id, name)
    
    return None

def import_region_from_json(file_path: Path) -> int:
    """Load one region detail JSON file and import it into the database."""
    data = load_downloaded_json(file_path)

    if not isinstance(data, dict):
        return 0
    
    region_record = parse_region_detail(data)

    if region_record is None:
        return 0
    
    import_regions([region_record])
    return 1

def download_all_region_ids() -> list[int]:
    """Download the region index and return a list of region IDs."""
    file_path = download_json(
        url="https://ref-data.everef.net/regions",
        destination_filename="regions.json",
    )
    data = load_downloaded_json(file_path)

    if not isinstance(data, list):
        return []
    
    region_ids: list[int] =[]
    for value in data:
        if isinstance(value, int):
            region_ids.append(value)

    return region_ids

def download_and_import_all_regions() -> int:
    """
    Download all region detail files, import region_id/name records into database,
    and return thre number of successfully imported records.
    """
    region_ids = download_all_region_ids()
    imported_count = 0

    for region_id in region_ids:
        print(f"Downloading region: {region_id}...")

        file_path = download_json(
            url=f"https://ref-data.everef.net/regions/{region_id}",
            destination_filename=f"region_{region_id}.json",
        )
        imported_count += import_region_from_json(file_path)

    return imported_count

def parse_items_from_reference_data(data: dict | list) -> list[tuple[int, str]]:
    """
    Parse item records from EVE Ref-style reference data.

    Returns a list of:
    (type_id, name
    """
    item_records: list[tuple[int,str]] = []

    # Case 1: keyed object, likely shape for EVE Ref
    if isinstance(data, dict):
        for key, record in data.items():
            if not isinstance(record, dict):
                continue

            type_id = record.get("type_id")
            name = extract_english_name(record.get("name"))

            # Fallback: if type_id is missing, try the outer key
            if not isinstance(type_id, int):
                try:
                    type_id = int(key)
                except (TypeError, ValueError):
                    continue
            
            if isinstance(type_id, int) and isinstance(name, str):
                item_records.append((type_id, name))
    # Case 2: list of item dicts
    elif isinstance(data, list):
        for record in data:
            if not isinstance(record, dict):
                continue

            type_id = record.get("type_id")
            name = extract_english_name(record.get("name"))

            if isinstance(type_id, int) and isinstance(name, str):
                item_records.append((type_id, name))
    
    return item_records

def import_items_from_json(file_path: Path) -> int:
    """Load item reference data from JSON file and import it into the database."""
    data = load_downloaded_json(file_path)
    item_records = parse_items_from_reference_data(data)
    import_items(item_records)
    return len(item_records)

