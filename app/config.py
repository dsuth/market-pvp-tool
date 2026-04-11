from pathlib import Path

## find the project root folder.
## app/config.py -> app/ -> project root
BASE_DIR = Path(__file__).resolve().parent.parent

## data folders
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# database file
DB_PATH = BASE_DIR / "market.db"

# App settings
APP_NAME = "Market PVP Tool"

# Starter items to track
TRACKED_ITEMS = [
    "Tristan",
    "Hobgoblin I",
    "Warrior I",
    "Antimatter Charge S",
]

# Placeholder IDs for later
# Fill these in once we wire up reference data and market filtering
TARGET_REGION_NAME = "Sinq Laison"
HOME_SYSTEM_NAME = "Stacmon"

# Ensure directories exist, if not, create them
def ensure_directories() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    RAW_DATA_DIR.mkdir(exist_ok=True)
    PROCESSED_DATA_DIR.mkdir(exist_ok=True)
