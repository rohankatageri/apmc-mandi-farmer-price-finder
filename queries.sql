-- 1. Find the Highest-Paying APMC Mandi in Each State for Today
SELECT 
    state,
    district,
    market,
    commodity,
    modal_price AS modal_price_kg,
    RANK() OVER (PARTITION BY state, commodity ORDER BY modal_price DESC) AS price_rank
FROM daily_prices
WHERE record_date = (SELECT MAX(record_date) FROM daily_prices);

-- 2. Compare Today's Highest Price vs. State Average (Farmer Extra Gain)
SELECT 
    state,
    commodity,
    ROUND(MAX(modal_price), 2) AS highest_price_kg,
    ROUND(AVG(modal_price), 2) AS avg_price_kg,
    ROUND(MAX(modal_price) - AVG(modal_price), 2) AS extra_farmer_gain_kg
FROM daily_prices
WHERE record_date = (SELECT MAX(record_date) FROM daily_prices)
GROUP BY state, commodity
ORDER BY extra_farmer_gain_kg DESC;

-- 3. 7-Day Price Trend Summary (Low, Average, High)
SELECT 
    commodity,
    ROUND(MIN(modal_price), 2) AS week_low_kg,
    ROUND(AVG(modal_price), 2) AS week_avg_kg,
    ROUND(MAX(modal_price), 2) AS week_high_kg
FROM daily_prices
GROUP BY commodity
ORDER BY week_high_kg DESC;
