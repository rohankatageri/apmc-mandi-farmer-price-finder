# 🌾 APMC Farmer Mandi Price Finder
* `This is Link=` https://apmc-mandi-farmer-price-finder-edugy342a5yaaeekvpfatr.streamlit.app/

An end-to-end data analytics web application and BI dashboard built to help Indian farmers find the highest-paying APMC wholesale mandi for their vegetables, track 7-day price trends, and calculate net extra earnings after transport costs.

## 📊 Power BI Executive Dashboard
![APMC Farmer Market Analysis](dashboard_preview.png)

## 🚀 Key Features
* **Highest-Paying Mandi Finder:** Ranks All-India APMC markets from highest to lowest modal price (`₹/kg` and `₹/Quintal`) and highlights extra earnings (`+₹/kg`) compared to the district/state average.
* **7-Day Rolling Price Trend:** Tracks weekly price movements (`Low`, `Average`, `High`) to help farmers decide whether to sell immediately or monitor nearby markets.
* **Net Profit After Transport Calculator:** Computes actual net extra profit after deducting vehicle/transport costs based on harvest quantity.
* **Automated Daily Pipeline:** Uses Python and GitHub Actions to fetch, clean, and update daily APMC rates automatically.

## 🛠️ Tech Stack
* **Data Ingestion & Cleaning:** Python (`requests`, `pandas`, `numpy`)
* **Database & SQL Analytics:** SQLite (`apmc.db`), SQL (`RANK()`, window functions, aggregations in `queries.sql`)
* **Web Application:** Streamlit (`app.py`)
* **Business Intelligence:** Microsoft Power BI (`APMC_Farmer_Dashboard.pbix`)
* **Automation & Hosting:** GitHub Actions & Streamlit Community Cloud

## 📂 Project Structure
* `etl1.py` — Automated ETL pipeline fetching and standardizing quintal prices to `₹/kg`.
* `apmc.db` — SQLite relational database storing rolling 7-day APMC vegetable prices.
* `queries.sql` — Analytical SQL queries for mandi ranking and weekly volatility.
* `app.py` — Interactive Streamlit web app for farmers.
* `APMC_Farmer_Dashboard.pbix` — Power BI report with DAX KPIs and state/market comparisons.

