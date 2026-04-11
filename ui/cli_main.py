from app.config import (
    APP_NAME,
    BASE_DIR,
    DATA_DIR,
    PROCESSED_DATA_DIR,
    RAW_DATA_DIR,
    DB_PATH,
    TRACKED_ITEMS,
    ensure_directories,
)
from app.db import initialise_database, get_connection
from app.queries import (
    seed_test_items,
    get_all_items,
    get_item_by_name,
    get_item_by_type_id,
)

from app.downloader import download_json

def main() -> None:
    ensure_directories()
    initialise_database()
    seed_test_items()

    print(f"{APP_NAME} is starting...")
    print(f"Database initialised at: {DB_PATH}")
    
    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()

    print("Tables found in database:")
    for table in tables:
        print(f" - {table[0]}")

    print("All items:")
    all_items = get_all_items()
    for type_id, name in all_items:
        print(f" - {type_id}: {name}")

    print()
    print("Lookup by name:")
    item = get_item_by_name("Tristan")
    print(item)
    
    print()
    print("Lookup by type_id:")
    item = get_item_by_type_id("2454")
    print(item)

    print()
    print("Downloading test reference data...")
    saved_path = download_json(
        url="https://ref-data.everef.net/regions/10000032",
        destination_filename="region_sinq_laison.json",
    )


if __name__ == "__main__":
    main()
