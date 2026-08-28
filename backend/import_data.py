import sqlite3
import csv
import os


# ---------------------------------------
# PATHS
# ---------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSV_FILE = os.path.join(
    BASE_DIR,
    "data",
    "cleaned_flights.csv"
)

DB_FILE = os.path.join(
    BASE_DIR,
    "data",
    "air360.db"
)


# ---------------------------------------
# CHECK CSV
# ---------------------------------------

if not os.path.exists(CSV_FILE):
    print("ERROR: cleaned_flights.csv was not found.")
    print("Expected location:")
    print(CSV_FILE)
    exit()


# ---------------------------------------
# CONNECT DATABASE
# ---------------------------------------

connection = sqlite3.connect(DB_FILE)

cursor = connection.cursor()


# ---------------------------------------
# CLEAR OLD DATA
# ---------------------------------------

cursor.execute("DELETE FROM flights")


# ---------------------------------------
# READ CSV
# ---------------------------------------

with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:

    reader = csv.DictReader(file)

    rows = []

    for row in reader:

        rows.append(
            (
                row["source"],
                row["airline"],
                row["origin"],
                row["destination"],
                row["booking_window"],
                float(row["price"])
            )
        )


# ---------------------------------------
# INSERT DATA
# ---------------------------------------

cursor.executemany(
    """
    INSERT INTO flights
    (
        source,
        airline,
        origin,
        destination,
        booking_window,
        price
    )
    VALUES (?, ?, ?, ?, ?, ?)
    """,
    rows
)


# ---------------------------------------
# SAVE
# ---------------------------------------

connection.commit()


# ---------------------------------------
# VERIFY
# ---------------------------------------

cursor.execute(
    "SELECT COUNT(*) FROM flights"
)

total = cursor.fetchone()[0]


print()
print("==============================")
print("AIR360 DATABASE IMPORT")
print("==============================")
print()
print("CSV file:")
print(CSV_FILE)
print()
print("Records imported:", total)
print()
print("Database:")
print(DB_FILE)
print()
print("==============================")


connection.close()