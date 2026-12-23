# Mutual Fund Analytics - Data Dictionary

## Project Overview

This document describes the columns, data types, business definitions and source files used in the Mutual Fund Analytics project.

## Dataset Documentation

### Dataset: `investor_transactions_cleaned.csv`

**Source reference:** `data/processed\investor_transactions_cleaned.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| investor_id | str | Add the business definition for this column. |
| transaction_date | str | Date on which the investor transaction occurred. |
| amfi_code | int64 | Unique AMFI scheme identification code. |
| transaction_type | str | Type of transaction: SIP, Lumpsum or Redemption. |
| amount_inr | int64 | Add the business definition for this column. |
| state | str | State associated with the investor or transaction. |
| city | str | Add the business definition for this column. |
| city_tier | str | Add the business definition for this column. |
| age_group | str | Add the business definition for this column. |
| gender | str | Add the business definition for this column. |
| annual_income_lakh | float64 | Add the business definition for this column. |
| payment_mode | str | Add the business definition for this column. |
| kyc_status | str | Investor Know Your Customer verification status. |

### Dataset: `nav_history_cleaned.csv`

**Source reference:** `data/processed\nav_history_cleaned.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| amfi_code | int64 | Unique AMFI scheme identification code. |
| date | str | Date associated with the NAV or financial record. |
| nav | float64 | Net Asset Value per unit of the mutual fund. |

### Dataset: `scheme_performance_cleaned.csv`

**Source reference:** `data/processed\scheme_performance_cleaned.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| amfi_code | int64 | Unique AMFI scheme identification code. |
| scheme_name | str | Add the business definition for this column. |
| fund_house | str | Asset Management Company managing the fund. |
| category | str | Broad category of the mutual fund. |
| plan | str | Add the business definition for this column. |
| return_1yr_pct | float64 | Add the business definition for this column. |
| return_3yr_pct | float64 | Add the business definition for this column. |
| return_5yr_pct | float64 | Add the business definition for this column. |
| benchmark_3yr_pct | float64 | Add the business definition for this column. |
| alpha | float64 | Add the business definition for this column. |
| beta | float64 | Add the business definition for this column. |
| sharpe_ratio | float64 | Add the business definition for this column. |
| sortino_ratio | float64 | Add the business definition for this column. |
| std_dev_ann_pct | float64 | Add the business definition for this column. |
| max_drawdown_pct | float64 | Add the business definition for this column. |
| aum_crore | int64 | Add the business definition for this column. |
| expense_ratio_pct | float64 | Add the business definition for this column. |
| morningstar_rating | int64 | Add the business definition for this column. |
| risk_grade | str | Risk classification assigned to the fund. |
| return_1yr_pct_anomaly | bool | Add the business definition for this column. |
| return_3yr_pct_anomaly | bool | Add the business definition for this column. |
| return_5yr_pct_anomaly | bool | Add the business definition for this column. |

### Dataset: `Axis_Bluechip_nav.csv`

**Source reference:** `data/raw\Axis_Bluechip_nav.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| date | str | Date associated with the NAV or financial record. |
| nav | float64 | Net Asset Value per unit of the mutual fund. |

### Dataset: `ICICI_Bluechip_nav.csv`

**Source reference:** `data/raw\ICICI_Bluechip_nav.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| date | str | Date associated with the NAV or financial record. |
| nav | float64 | Net Asset Value per unit of the mutual fund. |

### Dataset: `Kotak_Bluechip_nav.csv`

**Source reference:** `data/raw\Kotak_Bluechip_nav.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| date | str | Date associated with the NAV or financial record. |
| nav | float64 | Net Asset Value per unit of the mutual fund. |

### Dataset: `Nippon_Large_Cap_nav.csv`

**Source reference:** `data/raw\Nippon_Large_Cap_nav.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| date | str | Date associated with the NAV or financial record. |
| nav | float64 | Net Asset Value per unit of the mutual fund. |

### Dataset: `SBI_Bluechip_nav.csv`

**Source reference:** `data/raw\SBI_Bluechip_nav.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| date | str | Date associated with the NAV or financial record. |
| nav | float64 | Net Asset Value per unit of the mutual fund. |

### Dataset: `aum_by_fund_house.csv`

**Source reference:** `data/raw\aum_by_fund_house.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| date | str | Date associated with the NAV or financial record. |
| fund_house | str | Asset Management Company managing the fund. |
| aum_lakh_crore | float64 | Add the business definition for this column. |
| aum_crore | int64 | Add the business definition for this column. |
| num_schemes | int64 | Add the business definition for this column. |

### Dataset: `benchmark_indices.csv`

**Source reference:** `data/raw\benchmark_indices.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| date | str | Date associated with the NAV or financial record. |
| index_name | str | Add the business definition for this column. |
| close_value | float64 | Add the business definition for this column. |

### Dataset: `category_inflows.csv`

**Source reference:** `data/raw\category_inflows.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| month | str | Add the business definition for this column. |
| category | str | Broad category of the mutual fund. |
| net_inflow_crore | float64 | Add the business definition for this column. |

### Dataset: `fund_master.csv`

**Source reference:** `data/raw\fund_master.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| amfi_code | int64 | Unique AMFI scheme identification code. |
| fund_house | str | Asset Management Company managing the fund. |
| scheme_name | str | Add the business definition for this column. |
| category | str | Broad category of the mutual fund. |
| sub_category | str | Specific classification of the mutual fund. |
| plan | str | Add the business definition for this column. |
| launch_date | str | Add the business definition for this column. |
| benchmark | str | Add the business definition for this column. |
| expense_ratio_pct | float64 | Add the business definition for this column. |
| exit_load_pct | float64 | Add the business definition for this column. |
| min_sip_amount | int64 | Add the business definition for this column. |
| min_lumpsum_amount | int64 | Add the business definition for this column. |
| fund_manager | str | Add the business definition for this column. |
| risk_category | str | Add the business definition for this column. |
| sebi_category_code | str | Add the business definition for this column. |

### Dataset: `hdfc_top_100_nav.csv`

**Source reference:** `data/raw\hdfc_top_100_nav.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| date | str | Date associated with the NAV or financial record. |
| nav | float64 | Net Asset Value per unit of the mutual fund. |

### Dataset: `industry_folio_count.csv`

**Source reference:** `data/raw\industry_folio_count.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| month | str | Add the business definition for this column. |
| total_folios_crore | float64 | Add the business definition for this column. |
| equity_folios_crore | float64 | Add the business definition for this column. |
| debt_folios_crore | float64 | Add the business definition for this column. |
| hybrid_folios_crore | float64 | Add the business definition for this column. |
| others_folios_crore | float64 | Add the business definition for this column. |

### Dataset: `investor_transactions.csv`

**Source reference:** `data/raw\investor_transactions.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| investor_id | str | Add the business definition for this column. |
| transaction_date | str | Date on which the investor transaction occurred. |
| amfi_code | int64 | Unique AMFI scheme identification code. |
| transaction_type | str | Type of transaction: SIP, Lumpsum or Redemption. |
| amount_inr | int64 | Add the business definition for this column. |
| state | str | State associated with the investor or transaction. |
| city | str | Add the business definition for this column. |
| city_tier | str | Add the business definition for this column. |
| age_group | str | Add the business definition for this column. |
| gender | str | Add the business definition for this column. |
| annual_income_lakh | float64 | Add the business definition for this column. |
| payment_mode | str | Add the business definition for this column. |
| kyc_status | str | Investor Know Your Customer verification status. |

### Dataset: `monthly_sip_inflows.csv`

**Source reference:** `data/raw\monthly_sip_inflows.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| month | str | Add the business definition for this column. |
| sip_inflow_crore | int64 | Add the business definition for this column. |
| active_sip_accounts_crore | float64 | Add the business definition for this column. |
| new_sip_accounts_lakh | float64 | Add the business definition for this column. |
| sip_aum_lakh_crore | float64 | Add the business definition for this column. |
| yoy_growth_pct | float64 | Add the business definition for this column. |

### Dataset: `nav_history.csv`

**Source reference:** `data/raw\nav_history.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| amfi_code | int64 | Unique AMFI scheme identification code. |
| date | str | Date associated with the NAV or financial record. |
| nav | float64 | Net Asset Value per unit of the mutual fund. |

### Dataset: `portfolio_holdings.csv`

**Source reference:** `data/raw\portfolio_holdings.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| amfi_code | int64 | Unique AMFI scheme identification code. |
| stock_symbol | str | Add the business definition for this column. |
| stock_name | str | Add the business definition for this column. |
| sector | str | Add the business definition for this column. |
| weight_pct | float64 | Add the business definition for this column. |
| market_value_cr | float64 | Add the business definition for this column. |
| current_price_inr | float64 | Add the business definition for this column. |
| portfolio_date | str | Add the business definition for this column. |

### Dataset: `scheme_performance.csv`

**Source reference:** `data/raw\scheme_performance.csv`

| Column Name | Data Type | Business Definition |
|---|---|---|
| amfi_code | int64 | Unique AMFI scheme identification code. |
| scheme_name | str | Add the business definition for this column. |
| fund_house | str | Asset Management Company managing the fund. |
| category | str | Broad category of the mutual fund. |
| plan | str | Add the business definition for this column. |
| return_1yr_pct | float64 | Add the business definition for this column. |
| return_3yr_pct | float64 | Add the business definition for this column. |
| return_5yr_pct | float64 | Add the business definition for this column. |
| benchmark_3yr_pct | float64 | Add the business definition for this column. |
| alpha | float64 | Add the business definition for this column. |
| beta | float64 | Add the business definition for this column. |
| sharpe_ratio | float64 | Add the business definition for this column. |
| sortino_ratio | float64 | Add the business definition for this column. |
| std_dev_ann_pct | float64 | Add the business definition for this column. |
| max_drawdown_pct | float64 | Add the business definition for this column. |
| aum_crore | int64 | Add the business definition for this column. |
| expense_ratio_pct | float64 | Add the business definition for this column. |
| morningstar_rating | int64 | Add the business definition for this column. |
| risk_grade | str | Risk classification assigned to the fund. |

## Database Tables

The SQLite database uses the following star-schema tables:

- **dim_fund:** Stores mutual fund descriptive information.
- **dim_date:** Stores calendar date information.
- **fact_nav:** Stores historical NAV measurements.
- **fact_transactions:** Stores investor transaction records.
- **fact_performance:** Stores mutual fund return and expense information.
- **fact_aum:** Stores Assets Under Management measurements.

## Data Sources

- Raw CSV files: `data/raw/`
- Cleaned CSV files: `data/processed/`
- SQLite database: `bluestock_mf.db`
- Live NAV API: `https://api.mfapi.in/`
