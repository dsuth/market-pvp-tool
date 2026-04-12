from pprint import pprint

from app.config import APP_NAME, DB_PATH, ensure_directories
from app.db import initialise_database, get_connection
from app.downloader import download_json, load_downloaded_json
from app.importer import import_region_from_json, download_and_import_all_regions
from app.queries import get_all_regions, get_region_by_id


def main() -> None:
    ensure_directories()
    initialise_database()

    print(f"{APP_NAME} is starting...")
    print(f"Database initialised at: {DB_PATH}")

    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()

    print("\nTables found in database:")
    for table in tables:
        print(f" - {table[0]}")

    print("\nDownloading and importing all regions...")
    imported_count = download_and_import_all_regions()
    print(f"\nImported {imported_count} regions")
    
    print("\nAll regions:")
    all_regions = get_all_regions()
    for region_id, name in all_regions:
        print(f" - {region_id}: {name}")

    print("\nLookup by region_id:")
    region = get_region_by_id(10000032)
    print(region)


if __name__ == "__main__":
    main()