import pandas as pd
import os
import glob

output_file = "data_dictionary.md"

# Find all CSV files
raw_files = glob.glob("data/raw/*.csv")
processed_files = glob.glob("data/processed/*.csv")

all_files = raw_files + processed_files

# Business definitions for common columns
definitions = {
    "amfi_code": "Unique AMFI scheme identification code.",
    "scheme_code": "Unique mutual fund scheme identification code.",
    "fund_name": "Name of the mutual fund scheme.",
    "fund_house": "Asset Management Company managing the fund.",
    "category": "Broad category of the mutual fund.",
    "sub_category": "Specific classification of the mutual fund.",
    "risk_grade": "Risk classification assigned to the fund.",
    "date": "Date associated with the NAV or financial record.",
    "transaction_date": "Date on which the investor transaction occurred.",
    "nav": "Net Asset Value per unit of the mutual fund.",
    "amount": "Monetary value of the investor transaction.",
    "transaction_type": "Type of transaction: SIP, Lumpsum or Redemption.",
    "kyc_status": "Investor Know Your Customer verification status.",
    "expense_ratio": "Annual expenses charged by the mutual fund as a percentage of assets.",
    "return_1y": "Fund return over one year.",
    "return_3y": "Fund return over three years.",
    "return_5y": "Fund return over five years.",
    "aum": "Assets Under Management of the fund.",
    "state": "State associated with the investor or transaction."
}

with open(output_file, "w", encoding="utf-8") as file:

    file.write("# Mutual Fund Analytics - Data Dictionary\n\n")

    file.write("## Project Overview\n\n")
    file.write(
        "This document describes the columns, data types, "
        "business definitions and source files used in the "
        "Mutual Fund Analytics project.\n\n"
    )

    file.write("## Dataset Documentation\n\n")

    for path in sorted(set(all_files)):

        df = pd.read_csv(path)

        filename = os.path.basename(path)

        file.write(f"### Dataset: `{filename}`\n\n")
        file.write(f"**Source reference:** `{path}`\n\n")

        file.write("| Column Name | Data Type | Business Definition |\n")
        file.write("|---|---|---|\n")

        for column in df.columns:

            dtype = str(df[column].dtype)

            definition = definitions.get(
                column.lower(),
                "Add the business definition for this column."
            )

            file.write(
                f"| {column} | {dtype} | {definition} |\n"
            )

        file.write("\n")

    file.write("## Database Tables\n\n")

    file.write(
        "The SQLite database uses the following star-schema tables:\n\n"
    )

    tables = {
        "dim_fund": "Stores mutual fund descriptive information.",
        "dim_date": "Stores calendar date information.",
        "fact_nav": "Stores historical NAV measurements.",
        "fact_transactions": "Stores investor transaction records.",
        "fact_performance": "Stores mutual fund return and expense information.",
        "fact_aum": "Stores Assets Under Management measurements."
    }

    for table, description in tables.items():
        file.write(f"- **{table}:** {description}\n")

    file.write("\n## Data Sources\n\n")
    file.write(
        "- Raw CSV files: `data/raw/`\n"
        "- Cleaned CSV files: `data/processed/`\n"
        "- SQLite database: `bluestock_mf.db`\n"
        "- Live NAV API: `https://api.mfapi.in/`\n"
    )

print("Data dictionary generated successfully!")
print("Saved as:", output_file)
