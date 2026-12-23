
-- ==========================================
-- MUTUAL FUND ANALYTICS
-- 10 ANALYTICAL SQL QUERIES
-- ==========================================


-- 1. TOP 5 FUNDS BY AUM
SELECT
    f.fund_name,
    SUM(a.aum) AS total_aum
FROM fact_aum a
JOIN dim_fund f
    ON a.amfi_code = f.amfi_code
GROUP BY f.amfi_code, f.fund_name
ORDER BY total_aum DESC
LIMIT 5;


-- 2. AVERAGE NAV PER MONTH
SELECT
    d.year,
    d.month,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d
    ON n.date_id = d.date_id
GROUP BY d.year, d.month
ORDER BY d.year, d.month;


-- 3. SIP YEAR-ON-YEAR GROWTH
WITH yearly_sip AS (
    SELECT
        d.year,
        SUM(t.amount) AS total_sip
    FROM fact_transactions t
    JOIN dim_date d
        ON t.date_id = d.date_id
    WHERE t.transaction_type = 'SIP'
    GROUP BY d.year
)
SELECT
    year,
    total_sip,
    LAG(total_sip) OVER (ORDER BY year) AS previous_year_sip,
    ROUND(
        (total_sip - LAG(total_sip) OVER (ORDER BY year))
        * 100.0 /
        NULLIF(LAG(total_sip) OVER (ORDER BY year), 0),
        2
    ) AS growth_percentage
FROM yearly_sip
ORDER BY year;


-- 4. TRANSACTIONS BY STATE
SELECT
    state,
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;


-- 5. FUNDS WITH EXPENSE RATIO BELOW 1%
SELECT
    f.fund_name,
    p.expense_ratio
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
WHERE p.expense_ratio < 1.0
ORDER BY p.expense_ratio ASC;


-- 6. TOP 5 FUNDS BY ONE-YEAR RETURN
SELECT
    f.fund_name,
    MAX(p.return_1y) AS one_year_return
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
GROUP BY f.amfi_code, f.fund_name
ORDER BY one_year_return DESC
LIMIT 5;


-- 7. AVERAGE ONE-YEAR RETURN BY FUND CATEGORY
SELECT
    f.category,
    ROUND(AVG(p.return_1y), 2) AS average_return
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
GROUP BY f.category
ORDER BY average_return DESC;


-- 8. TOTAL REDEMPTION AMOUNT BY STATE
SELECT
    state,
    SUM(amount) AS total_redemption
FROM fact_transactions
WHERE transaction_type = 'Redemption'
GROUP BY state
ORDER BY total_redemption DESC;


-- 9. MONTHLY NAV TREND FOR EACH FUND
SELECT
    f.fund_name,
    d.year,
    d.month,
    ROUND(AVG(n.nav), 2) AS monthly_average_nav
FROM fact_nav n
JOIN dim_fund f
    ON n.amfi_code = f.amfi_code
JOIN dim_date d
    ON n.date_id = d.date_id
GROUP BY f.amfi_code, f.fund_name, d.year, d.month
ORDER BY f.fund_name, d.year, d.month;


-- 10. TRANSACTION DISTRIBUTION BY TYPE
SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_amount,
    ROUND(AVG(amount), 2) AS average_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount DESC;
