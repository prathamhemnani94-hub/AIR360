import sqlite3
from pathlib import Path


# Location of the SQLite database
DATABASE_PATH = Path("../data/air360.db")


def get_connection():
    """
    Creates and returns a connection to the AIR360 SQLite database.
    """
    connection = sqlite3.connect(DATABASE_PATH)

    # Allows us to access database columns by name
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    """
    Creates the flights table if it does not already exist.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS flights (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            source TEXT,
            airline TEXT,
            origin TEXT,
            destination TEXT,
            booking_window TEXT,
            price REAL
        )
    """)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    initialize_database()
    print("AIR360 database initialized successfully.")