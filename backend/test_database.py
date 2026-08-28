from database import get_connection


connection = get_connection()

# Count all flight observations
count = connection.execute(
    "SELECT COUNT(*) FROM flights"
).fetchone()[0]

print("Total flight observations:", count)


# Display the first 5 records
rows = connection.execute(
    "SELECT * FROM flights LIMIT 5"
).fetchall()

print("\nFirst 5 records:")

for row in rows:
    print(dict(row))


connection.close()