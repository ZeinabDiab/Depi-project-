<div align="center">

<img src="assets/banner.png" alt="Stock Vision banner" width="100%"/>

# 📈 Stock Vision
### Stock Market Analytics & Investment Decision Support Dashboard

**From raw Egyptian Exchange (EGX) market data to clear, interactive insights — with Python, SQL Server, and Power BI.**

![DEPI](https://img.shields.io/badge/DEPI-Professional%20Data%20Analysis-1E7BFF?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-yfinance%20·%20pandas-1FBF75?style=for-the-badge&logo=python&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL%20Server-StockDB-F0323C?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-6%20Pages-F5D90A?style=for-the-badge&logo=powerbi&logoColor=black)

</div>

---

## 🌟 Overview

Stock data is spread across many companies and trading dates, which makes it hard to monitor market direction, compare stocks, and understand risk from raw records alone.

**Stock Vision** solves this with one end-to-end workflow: it collects historical EGX prices from Yahoo Finance, cleans and validates them with Python, stores them in SQL Server, and exposes them through a six-page interactive Power BI dashboard.

The project was developed as part of the **Digital Egypt Pioneers Initiative (DEPI) – Professional Data Analysis Track**.

> The dashboard supports exploration and evaluation of historical data. It is **not** an automated trading system and does not promise investment outcomes.

## 👤 Who Is It For?

| Audience | What they get |
| --- | --- |
| **Individual investors** | Review stock movements and historical performance, and compare selected companies |
| **Finance learners** | Understand returns, trading volume, and volatility through visuals |
| **Analysts & researchers** | Work with structured datasets and interactive visuals to study market behavior |

## 🏗️ Architecture & Data Flow

<div align="center">
<img src="assets/architecture.png" alt="Stock Vision architecture and data flow" width="100%"/>
</div>

| Stage | Tool | What happens |
| --- | --- | --- |
| 01 Source | Yahoo Finance | Historical market data for EGX stock symbols |
| 02 Collect | Python | Download in batches, clean records, calculate `DailyReturn` |
| 03 Store | SQL Server | Raw and cleaned tables plus analytical views |
| 04 Analyze | Power BI | Data model, measures, and interactive dashboard |

**Incremental updates:** the Python script checks the latest stored date and revisits recent days so delayed records are captured.

## 🐍 Python Pipeline

- **Extraction:** reads stock symbols from an Excel file and downloads historical prices through `yfinance`.
- **Cleaning:** removes duplicates and invalid records, handles missing values, sorts by symbol and date, and calculates `DailyReturn`.
- **Quality checks:** non-null prices, positive prices, `High ≥ Low` validation, and rounded price fields.
- **Loading:** uses SQLAlchemy with staging tables and SQL `MERGE` logic to insert new rows and update existing ones.

**Libraries:** `yfinance` · `pandas` · `numpy` · `sqlalchemy` · `logging` · `datetime` · `time`

## 🗄️ SQL Server Database

Database: **`StockDB`** (SQL Server Express)

| Table | Purpose | Primary key |
| --- | --- | --- |
| `StockPrices` | Raw stock-price records | `Symbol` + `TradeDate` |
| `StockPrices_Clean` | Cleaned records including `DailyReturn` | `Symbol` + `TradeDate` |

| View | Description |
| --- | --- |
| `DimSymbol` | Unique stock symbols and names |
| `StockMetrics` | Historical price, volume, return, and traded value |
| `Latest` | Latest available row per stock plus an activity flag |
| `MarketDaily` | Daily market breadth, volume, value, and average return |
| `MonthlySummary` | Monthly averages, highs, lows, volume, and trading days |

SQL analysis queries cover: Market Overview, Top Gainers, Top Losers, Most Active Stocks, Monthly Analysis, Historical Performance, and Stock Details.

## 💹 Power BI Dashboard

A landing page links to six focused analytical pages, all sharing one dark financial visual style and consistent navigation.

<div align="center">
<img src="assets/screenshots/00_landing.jpg" alt="Landing page" width="85%"/>
</div>

### 01 · Market Overview
Total market value, volume, advancers and decliners, top gainers, top losers, most active stocks, trading-value trend, and market breadth.

<img src="assets/screenshots/01_market_overview.jpg" alt="Market Overview" width="100%"/>

### 02 · Latest Trading Day
Last close, daily change, price range, volume, and short-term price behavior for the latest available session.

<img src="assets/screenshots/02_latest_trading_day.jpg" alt="Latest Trading Day" width="100%"/>

### 03 · Market Screener
Compare return with trading volume, explore volume distribution with a treemap, inspect price versus return, and review a detailed stock table.

<img src="assets/screenshots/03_market_screener.jpg" alt="Market Screener" width="100%"/>

### 04 · Stock Performance
Analyze one stock over a chosen date range: latest price, period return, average daily return, highest price, total volume, price and return charts, and positive/negative day analysis.

<img src="assets/screenshots/04_stock_performance.jpg" alt="Stock Performance" width="100%"/>

### 05 · Stock Comparison
Compare two independently selected stocks over the same period: latest prices, period returns, total volume, price movement, and daily return and volume patterns.

<img src="assets/screenshots/05_stock_comparison.jpg" alt="Stock Comparison" width="100%"/>

### 06 · Risks & Volatility
Highest-risk stock, worst daily loss, average volatility, high-risk stock count, risk-versus-return scatter plot, and a volatility ranking with a risk table.

<img src="assets/screenshots/06_risks_volatility.jpg" alt="Risks and Volatility" width="100%"/>

## 📊 Key Metrics

| Metric | Description | Calculation |
| --- | --- | --- |
| Opening / Closing Price | Start and end of the daily price | `Open` / `Close` |
| Daily Return | Daily percentage price change | `((Close / Previous Close) - 1) × 100` |
| Daily Price Range | Intraday price difference | `High - Low` |
| Trading Volume | Number of shares traded | `Volume` |
| Average Trading Volume | Average daily trading activity | `AVG(Volume)` |
| Historical Volatility | Variation in daily returns | `STDEV(Returns)` |
| Period Return | Performance over a selected period | `((Last Close / First Close) - 1) × 100` |

## 🛠️ Technology Stack

| Technology | Purpose |
| --- | --- |
| Python | Data extraction, cleaning, transformation, and loading |
| SQL Server | Structured storage, analytical views, and reporting queries |
| Power BI | Data model, measures, and interactive dashboard |
| Yahoo Finance | Historical market data source |
| Git & GitHub | Version control and team collaboration |

## 📁 Repository Structure

```
Depi-project-/
├── code/             # Python source code and SQL scripts
├── documetation/     # Literature review, planning, and requirements
├── assets/           # README images and dashboard screenshots
└── README.md
```

## 🚀 Getting Started

1. **Clone the repository**
   ```bash
   git clone https://github.com/ZeinabDiab/Depi-project-.git
   cd Depi-project-
   ```
2. **Install Python dependencies**
   ```bash
   pip install yfinance pandas numpy sqlalchemy
   ```
3. **Prepare SQL Server** — create the `StockDB` database on SQL Server Express and run the table and view scripts from `code/`.
4. **Run the Python pipeline** to download, clean, and load the data.
5. **Open the Power BI report** and refresh it against `StockDB`.

## 📅 Project Timeline

| Phase | Task | Schedule |
| --- | --- | --- |
| 01 | Project Scope & Planning | Oct 13 – Oct 16 |
| 02 | Data Collection & Inspection | Oct 17 – Oct 21 |
| 03 | Data Cleaning & Transformation | Oct 22 – Oct 28 |
| 04 | Exploratory Data Analysis & KPIs | Oct 29 – Nov 5 |
| 05 | Data Modeling & Dashboard Development | Nov 6 – Nov 15 |
| 06 | Validation & Testing | Nov 16 – Nov 21 |
| 07 | Documentation & Presentation | Nov 22 – Nov 29 |
| 08 | Final Submission | Nov 30, 2026 |

## 📚 Documentation

All project documents are in the `documetation/` directory:

| Document | Description |
| --- | --- |
| 📄 Literature Review | Research background, data sources, and project implications |
| 📄 Project Planning & Management | Proposal, timeline, responsibilities, risks, and KPIs |
| 📄 Requirements Gathering | Project requirements and scope |

## 👥 Team

**Team Stock Vision** — Digital Egypt Pioneers Initiative (DEPI)

| Member | Role |
| --- | --- |
| أحمد عبدالحميد محمد الجندي | SQL Developer |
| أحمد عبدالباسط مصطفى | Python Developer |
| رقية محمد عبدالسلام شلبي | Python Developer |
| زينب عبدالمنعم دياب | SQL Developer & GitHub Manager |
| بيشوي سامي يوسف بقطر | Power BI Developer |
| محمد إبراهيم عبدالله غنيم | Power BI Developer |

**Trainer / Supervisor:** Eng. Adel Youssef

## ⚠️ Disclaimer

This project is for educational and analytical purposes only. Historical performance and volatility do not guarantee future returns. The dashboard supports data-driven analysis and does not provide investment recommendations.

---

<div align="center">

**📊 Turning Data Into Decisions · DEPI Professional Data Analysis**

</div>
