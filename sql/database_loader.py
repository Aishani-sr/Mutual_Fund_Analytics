import pandas as pd
import os
import glob
from sqlalchemy import create_engine, text

# 1. Create SQLite database connection
engine = create_engine("sqlite:///bluestock_mf.db")

# 2. Execute schema.sql to create the six database tables
with open("schema.sql", "r") as file:
    schema = file.read()

with engine.begin() as connection:
    for statement in schema.split(";"):
        statement = statement.strip()
        if statement:
            connection.exec_driver_sql(statement)

print("Database schema created successfully!")

# 3. Find all cleaned CSV files
folder_path = "data/processed"
csv_files = glob.glob(os.path.join(folder_path, "*_cleaned.csv"))

print("\nTotal cleaned CSV files found:", len(csv_files))

if not csv_files:
    raise FileNotFoundError("No cleaned CSV files found!")

# 4. Load each CSV into SQLite
for file in csv_files:

    df = pd.read_csv(file)

    # Generate table name from filename
    table_name = os.path.basename(file).replace(".csv", "")

    # Load dataset into SQLite
    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print("\nLoaded:", table_name)
    print("Source CSV rows:", len(df))

# 5. Verify row counts
print("\n========== ROW COUNT VERIFICATION ==========")

for file in csv_files:

    table_name = os.path.basename(file).replace(".csv", "")

    source_df = pd.read_csv(file)
    source_count = len(source_df)

    with engine.connect() as connection:
        db_count = connection.execute(
            text(f'SELECT COUNT(*) FROM "{table_name}"')
        ).scalar()

    print("\nTable:", table_name)
    print("CSV row count:", source_count)
    print("Database row count:", db_count)

    if source_count == db_count:
        print("Status: MATCH")
    else:
        print("Status: MISMATCH")

print("\nAll datasets loaded into SQLite!")
print("Database file: bluestock_mf.db")

engine.dispose()