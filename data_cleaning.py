
import pandas as pd
import os

# File paths
input_file = "data/raw/nav_history.csv"
output_file = "data/processed/nav_history_cleaned.csv"

# Create processed folder if it does not exist
os.makedirs("data/processed", exist_ok=True)

# Load dataset
df = pd.read_csv(input_file)

print("Original Dataset Shape:", df.shape)

# 1. Convert date column to datetime
df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce",
    dayfirst=True
)

# Remove records with invalid dates or missing AMFI codes
df = df.dropna(subset=["date", "amfi_code"])

# 2. Convert NAV into numeric format
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

# 3. Sort by AMFI code and date
df = df.sort_values(
    by=["amfi_code", "date"]
)

# 4. Forward-fill missing NAV values for each fund
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# 5. Remove duplicate records
df = df.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)

# 6. Validate NAV > 0
invalid_nav = df[df["nav"].isna() | (df["nav"] <= 0)]

print("\nInvalid NAV Records:", len(invalid_nav))

# Remove invalid NAV records
df = df[df["nav"].notna() & (df["nav"] > 0)]

# Sort again after cleaning
df = df.sort_values(
    by=["amfi_code", "date"]
)

# 7. Save cleaned dataset
df.to_csv(output_file, index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("Duplicate Records Remaining:", 
      df.duplicated(subset=["amfi_code", "date"]).sum())

print("\nCleaned NAV Dataset:")
print(df.head())

print("\nNAV cleaning completed successfully!")
print("Saved to:", output_file)

# Load investor transactions dataset
input_file = "data/raw/investor_transactions.csv"
output_file = "data/processed/investor_transactions_cleaned.csv"

os.makedirs("data/processed", exist_ok=True)

df = pd.read_csv(input_file)

print("Original Dataset Shape:", df.shape)

# 1. Standardise transaction types
df["transaction_type"] = (
    df["transaction_type"]
    .astype("string")
    .str.strip()
    .str.lower()
)

transaction_mapping = {
    "sip": "SIP",
    "lumpsum": "Lumpsum",
    "lump sum": "Lumpsum",
    "lump-sum": "Lumpsum",
    "redemption": "Redemption"
}

df["transaction_type"] = df["transaction_type"].map(
    transaction_mapping
)

# Check invalid transaction types
invalid_types = df[
    df["transaction_type"].isna()
]

print("\nInvalid Transaction Types:", len(invalid_types))

# 2. Convert amount to numeric
df["amount_inr"] = pd.to_numeric(
    df["amount_inr"],
    errors="coerce"
)

# Check invalid amounts
invalid_amounts = df[
    df["amount_inr"].isna() | (df["amount_inr"] <= 0)
]

print("Invalid Transaction Amounts:", len(invalid_amounts))

# Remove invalid amounts
df = df[
    df["amount_inr"].notna() & (df["amount_inr"] > 0)
]

# 3. Convert transaction date to datetime
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce",
    dayfirst=True
)

# Remove records with invalid dates
df = df.dropna(subset=["transaction_date"])

# 4. Standardise KYC status
df["kyc_status"] = (
    df["kyc_status"]
    .astype("string")
    .str.strip()
    .str.lower()
)

kyc_mapping = {
    "verified": "Verified",
    "complete": "Verified",
    "completed": "Verified",
    "pending": "Pending",
    "incomplete": "Pending",
    "rejected": "Rejected",
    "failed": "Rejected"
}

df["kyc_status"] = df["kyc_status"].map(kyc_mapping)

# Check invalid KYC values
invalid_kyc = df[
    df["kyc_status"].isna()
]

print("Invalid KYC Status Values:", len(invalid_kyc))

# 5. Remove duplicate transactions
df = df.drop_duplicates()

# 6. Save cleaned dataset
df.to_csv(output_file, index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("\nTransaction Types:")
print(df["transaction_type"].value_counts())

print("\nKYC Status:")
print(df["kyc_status"].value_counts())

print("\nCleaned Dataset:")
print(df.head())

print("\nTransaction cleaning completed!")
print("Saved to:", output_file)

# Load scheme performance dataset
input_file = "data/raw/scheme_performance.csv"
output_file = "data/processed/scheme_performance_cleaned.csv"

os.makedirs("data/processed", exist_ok=True)

df = pd.read_csv(input_file)

print("Original Dataset Shape:", df.shape)
print("\nColumns:", df.columns.tolist())

# 1. Identify return columns
return_columns = [
    col for col in df.columns
    if "return" in col.lower()
]

print("\nReturn Columns:", return_columns)

# 2. Convert return values to numeric
for col in return_columns:
    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

# 3. Flag unusual return values
# Assumption: returns are stored as percentages.
for col in return_columns:
    flag_column = col + "_anomaly"

    df[flag_column] = (
        (df[col] < -100) | (df[col] > 200)
    )

    print(
        f"Anomalies in {col}:",
        df[flag_column].sum()
    )

# 4. Convert expense ratio to numeric
df["expense_ratio_pct"] = pd.to_numeric(
    df["expense_ratio_pct"],
    errors="coerce"
)

# 5. Validate expense ratio
invalid_expense = df[
    df["expense_ratio_pct"].isna()
    | (df["expense_ratio_pct"] < 0.1)
    | (df["expense_ratio_pct"] > 2.5)
]

print("\nInvalid Expense Ratios:", len(invalid_expense))

# 6. Save cleaned dataset
df.to_csv(output_file, index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("\nExpense Ratio Summary:")
print(df["expense_ratio_pct"].describe())

print("\nCleaned Dataset:")
print(df.head())

print("\nScheme performance cleaning completed!")
print("Saved to:", output_file)
