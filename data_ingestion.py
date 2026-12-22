
import pandas as pd

# Load fund master
fund_master = pd.read_csv("data/raw/fund_master.csv")

print("=" * 50)
print("FUND MASTER EXPLORATION")
print("=" * 50)

# Display basic information
print("\nDataset Shape:")
print(fund_master.shape)

print("\nColumn Names:")
print(fund_master.columns.tolist())

# Unique fund houses
print("\nUNIQUE FUND HOUSES:")
print(fund_master["fund_house"].unique())

# Unique categories
print("\nUNIQUE CATEGORIES:")
print(fund_master["category"].unique())

# Unique sub-categories
print("\nUNIQUE SUB-CATEGORIES:")
print(fund_master["sub_category"].unique())

# Unique risk grades
print("\nUNIQUE RISK GRADES:")
print(fund_master["risk_category"].unique())

print("\nTotal Fund Houses:",
      fund_master["fund_house"].nunique())

print("Total Categories:",
      fund_master["category"].nunique())

print("Total Sub-Categories:",
      fund_master["sub_category"].nunique())

print("Total Risk Grades:",
      fund_master["risk_category"].nunique())

print("\nFUND MASTER EXPLORATION COMPLETED!")


# Load datasets
fund_master = pd.read_csv("data/raw/fund_master.csv")
nav_history = pd.read_csv("data/raw/nav_history.csv")

# Standardise scheme code columns
fund_master["amfi_code"] = pd.to_numeric(
    fund_master["amfi_code"], errors="coerce"
)

nav_history["amfi_code"] = pd.to_numeric(
    nav_history["amfi_code"], errors="coerce"
)

# Remove missing codes before comparison
master_codes = set(fund_master["amfi_code"].dropna())
nav_codes = set(nav_history["amfi_code"].dropna())

# Find missing and extra codes
missing_codes = master_codes - nav_codes
extra_codes = nav_codes - master_codes

# Find duplicates in fund master
duplicates = fund_master[
    fund_master["amfi_code"].duplicated()
]

# Display results
print("=" * 50)
print("AMFI CODE VALIDATION")
print("=" * 50)

print("\nTotal Fund Master Schemes:", len(master_codes))
print("Total NAV Schemes:", len(nav_codes))

print("\nMissing AMFI Codes:", missing_codes)
print("Number of Missing Codes:", len(missing_codes))

print("\nExtra AMFI Codes:", extra_codes)
print("Number of Extra Codes:", len(extra_codes))

print("\nDuplicate Scheme Codes:")
print(duplicates)

print("\nTotal Duplicate Records:", len(duplicates))

if len(missing_codes) == 0:
    print("\nAll fund master codes exist in NAV history.")
else:
    print("\nSome fund master codes are missing from NAV history.")
