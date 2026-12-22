
import requests
import pandas as pd
import os

# Five mutual fund schemes
schemes = {
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

# Create raw data folder
os.makedirs("data/raw", exist_ok=True)

# Fetch NAV data for each fund
for fund_name, scheme_code in schemes.items():

    print("\nFetching:", fund_name)

    # API URL
    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        # Send API request
        response = requests.get(url, timeout=30)

        # Check request status
        response.raise_for_status()

        # Convert JSON into Python dictionary
        data = response.json()

        # Check API response
        if not data.get("data"):
            print("No NAV data found for", fund_name)
            continue

        # Extract NAV records
        nav_data = data["data"]

        # Convert into DataFrame
        df = pd.DataFrame(nav_data)

        # Save as CSV
        filename = f"data/raw/{fund_name}_nav.csv"

        df.to_csv(filename, index=False)

        # Display information
        print("Fund:", data["meta"]["scheme_name"])
        print("Scheme Code:", scheme_code)
        print("Total NAV records:", len(df))
        print("Saved:", filename)

    except requests.exceptions.RequestException as e:
        print("API request failed:", e)

    except (ValueError, KeyError) as e:
        print("Invalid API response:", e)

print("\nAll fund downloads completed!")
