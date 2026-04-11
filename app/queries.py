from sqlite3 import Row
from app.db import get_connection

def seed_test_items() -> None:
    """Insert a few starter items into the items table."""
    test_items = [
        (593, "Tristan"),
        (2454, "Hobgoblin I"),
        (2486, "Warrior I"),
        (230, "Antimatter Charge S"),
    ]

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.executemany("""
            INSERT OR IGNORE INTO items (type_id, name)
            VALUES (?, ?)
          """, test_items)
        
        connection.commit()

def get_all_items() -> list[tuple[int, str]]:
    """Return all items from the items table."""
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT type_id, name
            FROM items
            ORDER BY name
            """)
        
        rows = cursor.fetchall()

    return rows

def get_item_by_name(name: str) -> tuple[int, str] | None:
    """Return one item by its exact name or None if not found."""
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT type_id, name
            FROM items
            WHERE name = ?
            """, (name,))
        
        row = cursor.fetchone()
    return row

def get_item_by_type_id(type_id: int) -> tuple[int, str] | None:
    """Return one item by its type_id, or None if not found."""
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT type_id, name
            FROM items
            WHERE type_id = ?
            """, (type_id,))
        
        row = cursor.fetchone()
    return row