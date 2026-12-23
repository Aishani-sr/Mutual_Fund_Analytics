
import sqlite3

# Connect to database
conn = sqlite3.connect("bluestock_mf.db")

# Enable foreign keys
conn.execute("PRAGMA foreign_keys = ON")

# Read SQL file
with open("queries.sql", "r") as file:
    sql = file.read()

# Split and execute individual queries
queries = [
    q.strip()
    for q in sql.split(";")
    if q.strip()
]

for i, query in enumerate(queries, start=1):

    print("\nQUERY", i)
    print("-" * 50)

    try:
        cursor = conn.execute(query)

        rows = cursor.fetchall()

        for row in rows:
            print(row)

        if not rows:
            print("No records found.")

    except sqlite3.Error as e:
        print("SQL Error:", e)

conn.close()
