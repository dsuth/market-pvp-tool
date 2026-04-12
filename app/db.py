import sqlite3
from sqlite3 import Connection

from app.config import DB_PATH

def get_connection() -> Connection:
    """Create and return a connection to an SQLite db"""
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON;")
    return connection

def create_tables() -> None:
    """Create database tables if they don't already exist"""
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS items (
                       type_id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL UNIQUE
                       )
                       """)
        
        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS market_orders (
                       order_id INTEGER PRIMARY KEY,
                       type_id INTEGER NOT NULL,
                       is_buy_order INTEGER NOT NULL,
                       price REAL NOT NULL,
                       volume_remain INTEGER NOT NULL,
                       system_id INTEGER,
                       region_id INTEGER,
                       station_id INTEGER,
                       issued TEXT,
                       snapshot_time TEXT,
                       FOREIGN KEY (type_id) REFERENCES items(type_id)
                       )
                       """)
        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS regions (
                       region_id INTEGER PRIMARY KEY,
                       name TEXT NOT NULL UNIQUE
                       )
                       """)
        connection.commit()

def initialise_database() -> None:
    """Initialise database by creating required tables"""
    create_tables()
