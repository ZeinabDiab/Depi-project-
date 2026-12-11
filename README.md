<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1E7BFF,50:0B1A3D,100:F0323C&height=240&section=header&text=STOCK%20VISION&fontSize=64&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=End-to-End%20Stock%20Market%20Analytics%20%7C%20EGX&descAlignY=58&descSize=20" width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=22&pause=1200&color=1E7BFF&center=true&vCenter=true&width=900&lines=Turning+raw+market+data+into+clear+insights;Python+%E2%86%92+SQL+Server+%E2%86%92+Power+BI;Six+interactive+dashboard+pages;DEPI+Professional+Data+Analysis+Track" alt="typing"/>

![DEPI](https://img.shields.io/badge/DEPI-Professional%20Data%20Analysis-1E7BFF?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-yfinance%20·%20pandas-1FBF75?style=for-the-badge&logo=python&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL%20Server-StockDB-F0323C?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-6%20Pages-F5D90A?style=for-the-badge&logo=powerbi&logoColor=black)
![Market](https://img.shields.io/badge/Market-EGX-0B1A3D?style=for-the-badge)

<br/>

<img src="assets/banner.png" alt="Stock Vision banner" width="100%"/>

### Stock Market Analytics & Investment Decision Support Dashboard

</div>

---

## 🌟 Overview

Stock data is spread across many companies and trading dates, which makes it hard to monitor market direction, compare stocks and understand risk from raw records alone.

**Stock Vision** solves this with one end-to-end workflow. It collects historical EGX prices from Yahoo Finance, cleans and validates them with Python, stores them in SQL Server, and exposes them through a six-page interactive Power BI dashboard.

The project was developed as part of the **Digital Egypt Pioneers Initiative (DEPI) – Professional Data Analysis Track**.

> 📌 The dashboard supports exploration and evaluation of historical data. It is **not** an automated trading system and does not promise investment outcomes.

<div align="center">

| 🟦 **6** Dashboard Pages | 🟩 **5** SQL Views | 🟨 **2** Core Tables | 🟥 **7** Query Categories |
| :---: | :---: | :---: | :---: |

</div>

## 👤 Who Is It For?

| 🟦 Individual Investors | 🟩 Finance Learners | 🟨 Analysts & Researchers |
| --- | --- | --- |
| Explore stock movements, review historical performance and compare selected companies | Understand returns, trading volume and volatility through visuals | Use structured datasets and interactive visuals to study market behavior |

---

## 🏗️ Architecture & Data Flow

```mermaid
%%{init: {'theme':'base','themeVariables':{'lineColor':'#8FA6C9','fontFamily':'Segoe UI, Arial','fontSize':'15px'}}}%%
flowchart LR
    A["📡 <b>01 SOURCE</b><br/>Yahoo Finance<br/>Historical EGX prices"] --> B["🐍 <b>02 COLLECT</b><br/>Python<br/>Download · Clean · DailyReturn"]
    B --> C["🗄️ <b>03 STORE</b><br/>SQL Server<br/>StockDB · MERGE upserts"]
    C --> D["📊 <b>04 ANALYZE</b><br/>Power BI<br/>Model · Measures · Dashboard"]
    D --> E["💡 <b>INSIGHTS</b><br/>Decision support"]

    style A fill:#1E7BFF,stroke:#ffffff,stroke-width:2px,color:#ffffff
    style B fill:#1FBF75,stroke:#ffffff,stroke-width:2px,color:#04122F
    style C fill:#F5D90A,stroke:#ffffff,stroke-width:2px,color:#04122F
    style D fill:#F0323C,stroke:#ffffff,stroke-width:2px,color:#ffffff
    style E fill:#0B1A3D,stroke:#1E7BFF,stroke-width:2px,color:#ffffff
```

<div align="center">
<img src="assets/architecture.png" alt="Full architecture diagram" width="100%"/>
</div>

**Incremental updates:** the Python script checks the latest stored date and revisits recent days so delayed records are captured.

---

## 🐍 Python Pipeline

```mermaid
%%{init: {'theme':'base','themeVariables':{'lineColor':'#8FA6C9'}}}%%
flowchart LR
    X["📥 <b>EXTRACT</b><br/>Symbols from Excel<br/>yfinance download"] --> Y["🧹 <b>CLEAN</b><br/>Remove duplicates<br/>Handle missing values"]
    Y --> Z["✅ <b>VALIDATE</b><br/>Positive prices<br/>High ≥ Low"]
    Z --> W["📤 <b>LOAD</b><br/>SQLAlchemy staging<br/>MERGE upsert"]

    style X fill:#1E7BFF,stroke:#fff,color:#fff
    style Y fill:#1FBF75,stroke:#fff,color:#04122F
    style Z fill:#F5D90A,stroke:#fff,color:#04122F
    style W fill:#F0323C,stroke:#fff,color:#fff
```

- **Extraction:** reads stock symbols from an Excel file and downloads historical prices through `yfinance`.
- **Cleaning:** removes duplicates and invalid records, handles missing values, sorts by symbol and date, and calculates `DailyReturn`.
- **Quality checks:** non-null prices, positive prices, `High ≥ Low` validation and rounded price fields.
- **Loading:** SQLAlchemy with staging tables and SQL `MERGE` logic inserts new rows and updates existing ones.

**Libraries:** `yfinance` · `pandas` · `numpy` · `sqlalchemy` · `logging` · `datetime` · `time`

---

## 🗄️ SQL Server Database

Database: **`StockDB`** (SQL Server Express)

```mermaid
%%{init: {'theme':'base','themeVariables':{'lineColor':'#8FA6C9'}}}%%
flowchart LR
    R[("<b>StockPrices</b><br/>Raw records")] --> C[("<b>StockPrices_Clean</b><br/>+ DailyReturn")]
    C --> V1["DimSymbol"]
    C --> V2["StockMetrics"]
    C --> V3["Latest"]
    C --> V4["MarketDaily"]
    C --> V5["MonthlySummary"]

    style R fill:#0B1A3D,stroke:#8FA6C9,stroke-width:2px,color:#fff
    style C fill:#1FBF75,stroke:#fff,stroke-width:2px,color:#04122F
    style V1 fill:#1E7BFF,stroke:#fff,color:#fff
    style V2 fill:#1E7BFF,stroke:#fff,color:#fff
    style V3 fill:#F5D90A,stroke:#fff,color:#04122F
    style V4 fill:#F0323C,stroke:#fff,color:#fff
    style V5 fill:#1E7BFF,stroke:#fff,color:#fff
```

| Table | Purpose | Primary key |
| --- | --- | --- |
| `StockPrices` | Raw stock-price records | `Symbol` + `TradeDate` |
| `StockPrices_Clean` | Cleaned records including `DailyReturn` | `Symbol` + `TradeDate` |

| View | Description |
| --- | --- |
| `DimSymbol` | Unique stock symbols and names |
| `StockMetrics` | Historical price, volume, return and traded value |
| `Latest` | Latest available row per stock plus an activity flag |
| `MarketDaily` | Daily market breadth, volume, value and average return |
| `MonthlySummary` | Monthly averages, highs, lows, volume and trading days |

**Analysis queries:** Market Overview · Top Gainers · Top Losers · Most Active Stocks · Monthly Analysis · Historical Performance · Stock Details

---

## 💹 Power BI Dashboard

A landing page links to six focused analytical pages that share one dark financial style and consistent navigation.

```mermaid
%%{init: {'theme':'base','themeVariables':{'lineColor':'#8FA6C9'}}}%%
flowchart TD
    L{{"🏠 <b>Landing Page</b><br/>Choose your view"}}
    L --> P1["🟦 <b>01 Market Overview</b><br/>Value · volume · breadth"]
    L --> P2["🟦 <b>02 Latest Trading Day</b><br/>Last close · daily change"]
    L --> P3["🟩 <b>03 Market Screener</b><br/>Return vs volume · treemap"]
    L --> P4["🟩 <b>04 Stock Performance</b><br/>One stock over a date range"]
    L --> P5["🟨 <b>05 Stock Comparison</b><br/>Two stocks side by side"]
    L --> P6["🟥 <b>06 Risks and Volatility</b><br/>Risk vs return · ranking"]

    style L fill:#0B1A3D,stroke:#1E7BFF,stroke-width:3px,color:#fff
    style P1 fill:#1E7BFF,stroke:#fff,color:#fff
    style P2 fill:#1E7BFF,stroke:#fff,color:#fff
    style P3 fill:#1FBF75,stroke:#fff,color:#04122F
    style P4 fill:#1FBF75,stroke:#fff,color:#04122F
    style P5 fill:#F5D90A,stroke:#fff,color:#04122F
    style P6 fill:#F0323C,stroke:#fff,color:#fff
```

| Page | What users can do |
| --- | --- |
| 🟦 **Market Overview** | Total value and volume, advancers and decliners, top gainers and losers, most active stocks, trading-value trend, market breadth |
| 🟦 **Latest Trading Day** | Last close, daily change, price range, volume and short-term price behavior |
| 🟩 **Market Screener** | Compare return with volume, volume treemap, price vs return, detailed stock table |
| 🟩 **Stock Performance** | Latest price, period return, average daily return, highest price, total volume, price and return charts, up/down days |
| 🟨 **Stock Comparison** | Compare two stocks: latest prices, period returns, total volume, price movement, return and volume patterns |
| 🟥 **Risks & Volatility** | Highest-risk stock, worst daily loss, average volatility, high-risk count, risk vs return scatter, volatility ranking |

---

## 📊 Key Metrics

| Metric | Description | Calculation |
| --- | --- | --- |
| 🟦 Opening / Closing Price | Start and end of the daily price | `Open` / `Close` |
| 🟩 Daily Return | Daily percentage price change | `((Close / Previous Close) - 1) × 100` |
| 🟨 Daily Price Range | Intraday price difference | `High - Low` |
| 🟥 Trading Volume | Number of shares traded | `Volume` |
| 🟦 Average Trading Volume | Average daily trading activity | `AVG(Volume)` |
| 🟩 Historical Volatility | Variation in daily returns | `STDEV(Returns)` |
| 🟨 Period Return | Performance over a selected period | `((Last Close / First Close) - 1) × 100` |

---

## 🛠️ Technology Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-1E7BFF?style=for-the-badge&logo=python&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL%20Server-F0323C?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-F5D90A?style=for-the-badge&logo=powerbi&logoColor=black)
![Pandas](https://img.shields.io/badge/Pandas-1FBF75?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-1E7BFF?style=for-the-badge&logo=numpy&logoColor=white)
![Yahoo Finance](https://img.shields.io/badge/Yahoo%20Finance-6001D2?style=for-the-badge&logo=yahoo&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-0B1A3D?style=for-the-badge&logo=github&logoColor=white)

</div>

---

## 📁 Repository Structure

```
Depi-project-/
├── 🐍 Python/         update_egx.py · EGX_Stocks.ipynb · EGX_stock_symbols.xlsx · update.log
├── 🗄️ SQL/            Views.sql · Queries.sql
├── 📊 Power BI/       Final Project DEPI.pbix · Dashboard.pdf
├── 🎞️ Presentation/   Stock_Vision_DEPI_Presentation_Final.pptx
├── 📄 Documents/      Literature review · Planning · Requirements
├── 🖼️ Infographic/    Infographic.jpeg
├── 🎨 assets/         README images
└── 📘 README.md
```

---

## 🚀 Getting Started

```bash
# 1. Clone the repository
git clone https://github.com/ZeinabDiab/Depi-project-.git
cd Depi-project-

# 2. Install Python dependencies
pip install yfinance pandas numpy sqlalchemy openpyxl
```

3. 🗄️ **SQL Server:** create the `StockDB` database on SQL Server Express, then run `SQL/Views.sql`.
4. 🐍 **Run the pipeline:** `python Python/update_egx.py` reads `EGX_stock_symbols.xlsx`, downloads and cleans the data, and loads it into `StockDB`.
5. 📊 **Power BI:** open `Power BI/Final Project DEPI.pbix` and refresh it against `StockDB`.
6. 🔍 **Explore:** `SQL/Queries.sql` holds the analysis queries.

---

## 📅 Project Timeline

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#1E7BFF','primaryTextColor':'#ffffff','taskBkgColor':'#1E7BFF','taskTextColor':'#ffffff','doneTaskBkgColor':'#1FBF75','doneTaskBorderColor':'#1FBF75','critBkgColor':'#F0323C','critBorderColor':'#F0323C','sectionBkgColor':'#0B1A3D','altSectionBkgColor':'#12285A','gridColor':'#23406F','todayLineColor':'#F5D90A'}}}%%
gantt
    dateFormat YYYY-MM-DD
    axisFormat %b %d
    section Plan
    Scope and Planning           :done, p1, 2026-10-13, 4d
    section Data
    Collection and Inspection    :done, p2, 2026-10-17, 5d
    Cleaning and Transformation  :done, p3, 2026-10-22, 7d
    Analysis and KPIs            :done, p4, 2026-10-29, 8d
    section Dashboard
    Modeling and Dashboard       :done, p5, 2026-11-06, 10d
    Validation and Testing       :done, p6, 2026-11-16, 6d
    section Delivery
    Documentation and Slides     :done, p7, 2026-11-22, 8d
    Final Submission             :crit, p8, 2026-11-30, 1d
```

---

## 📚 Documentation

| Document | Description |
| --- | --- |
| 📄 [Literature Review](Documents/Literature_Review.pdf) | Research background, data sources and project implications |
| 📄 [Project Planning & Management](Documents/Project_Planning_Management.pdf) | Proposal, timeline, responsibilities, risks and KPIs |
| 📄 [Requirements Gathering](Documents/Requirements_Gathering.pdf) | Project requirements and scope |

---

## 👥 Team Stock Vision

| Member | Role |
| --- | --- |
| 🟦 أحمد عبدالحميد محمد الجندي | SQL Developer |
| 🟩 أحمد عبدالباسط مصطفى | Python Developer |
| 🟨 رقية محمد عبدالسلام شلبي | Python Developer |
| 🟥 زينب عبدالمنعم دياب | SQL Developer & GitHub Manager |
| 🟦 بيشوي سامي يوسف بقطر | Power BI Developer |

**Trainer / Supervisor:** Eng. Adel Youssef

---

## ⚠️ Disclaimer

This project is for educational and analytical purposes only. Historical performance and volatility do not guarantee future returns. The dashboard supports data-driven analysis and does not provide investment recommendations.

<div align="center">

**📊 Turning Data Into Decisions · DEPI Professional Data Analysis**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:F0323C,50:0B1A3D,100:1E7BFF&height=140&section=footer" width="100%"/>

</div>
