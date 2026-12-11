import os
import time
import logging
from datetime import timedelta

import numpy as np
import pandas as pd
import yfinance as yf
import sqlalchemy as sa

# ======================= الإعدادات =======================
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # يشتغل من فولدر الملف دايماً
CSV_PATH = "EGX_stock_symbols.xlsx"
SERVER = r"localhost\SQLEXPRESS"
DB = "StockDB"
FIRST_START = "2025-01-01"  # بداية أول تحميل بس
BATCH_SIZE = 20  # عدد الأسهم في الطلب الواحد

logging.basicConfig(
    filename="update.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

engine = sa.create_engine(
    f"mssql+pyodbc://@{SERVER}/{DB}"
    "?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes",
    fast_executemany=True,
)

# ======================= إنشاء الجداول لو مش موجودة =======================
DDL = """
IF OBJECT_ID('dbo.StockPrices') IS NULL
CREATE TABLE dbo.StockPrices (
    Symbol VARCHAR(20) NOT NULL, Name NVARCHAR(200), TradeDate DATE NOT NULL,
    [Open] FLOAT, High FLOAT, Low FLOAT, [Close] FLOAT,
    AdjClose FLOAT, Volume BIGINT, Price FLOAT,
    CONSTRAINT PK_StockPrices PRIMARY KEY (Symbol, TradeDate));

IF OBJECT_ID('dbo.StockPrices_Clean') IS NULL
CREATE TABLE dbo.StockPrices_Clean (
    Symbol VARCHAR(20) NOT NULL, Name NVARCHAR(200), TradeDate DATE NOT NULL,
    [Open] FLOAT, High FLOAT, Low FLOAT, [Close] FLOAT,
    AdjClose FLOAT, Volume BIGINT, Price FLOAT, DailyReturn FLOAT,
    CONSTRAINT PK_StockPrices_Clean PRIMARY KEY (Symbol, TradeDate));
"""
with engine.begin() as c:
    c.execute(sa.text(DDL))

# ======================= قراءة الشركات =======================
companies = pd.read_excel(CSV_PATH)
companies.columns = companies.columns.str.strip()
companies = companies.rename(columns={"Company Name": "Name", "Ticker": "Symbol"})
companies["Symbol"] = companies["Symbol"].astype(str).str.strip()
companies["Name"] = companies["Name"].astype(str).str.strip()
companies = companies[~companies["Symbol"].isin(["", "nan", "None"])]
name_map = dict(zip(companies["Symbol"], companies["Name"]))
symbols = companies["Symbol"].drop_duplicates().tolist()

# ======================= تحديد تاريخ البداية (Incremental) =======================
with engine.connect() as c:
    last = c.execute(sa.text("SELECT MAX(TradeDate) FROM dbo.StockPrices")).scalar()
start = (
    (last - timedelta(days=7)).strftime("%Y-%m-%d") if last else FIRST_START
)  # نرجع 7 أيام لأن ياهو بيتأخر
logging.info(f"Start date = {start}")
print("Get Data From : ", start)


# ======================= التحميل =======================
def download_batch(batch, start):
    df = yf.download(
        batch,
        start=start,
        group_by="ticker",
        auto_adjust=False,
        progress=False,
        threads=True,
    )
    if df.empty:
        return pd.DataFrame()
    if not isinstance(df.columns, pd.MultiIndex):  # حماية لو سهم واحد
        df.columns = pd.MultiIndex.from_product([batch[:1], df.columns])
    df = (
        df.stack(level=0, future_stack=True)
        .reset_index()
        .rename(
            columns={"Date": "TradeDate", "Ticker": "Symbol", "Adj Close": "AdjClose"}
        )
    )
    return df


frames = []
for i in range(0, len(symbols), BATCH_SIZE):
    batch = symbols[i : i + BATCH_SIZE]
    try:
        part = download_batch(batch, start)
        if not part.empty:
            frames.append(part)
        print(f"Done {min(i + BATCH_SIZE, len(symbols))}/{len(symbols)}")
    except Exception as e:
        logging.error(f"Batch {i} failed: {e}")
    time.sleep(2)  # عشان ياهو ميعملش block

if not frames:
    print("No new Data")
    logging.info("No new data")
    raise SystemExit

raw = pd.concat(frames, ignore_index=True)
raw = raw.dropna(subset=["Close"])
raw.columns.name = None
raw["TradeDate"] = pd.to_datetime(raw["TradeDate"]).dt.date
raw["Name"] = raw["Symbol"].map(name_map)
raw["Price"] = raw["AdjClose"].fillna(raw["Close"])
raw = raw[
    [
        "Symbol",
        "Name",
        "TradeDate",
        "Open",
        "High",
        "Low",
        "Close",
        "AdjClose",
        "Volume",
        "Price",
    ]
]


# ======================= الـ Cleaning =======================
def clean(df):
    df = df.drop_duplicates(["Symbol", "TradeDate"]).copy()
    df = df.dropna(subset=["Close", "Price"])
    df = df[(df["Close"] > 0) & (df["High"] >= df["Low"])]
    df["Volume"] = df["Volume"].fillna(0).astype("int64")
    df = df.sort_values(["Symbol", "TradeDate"])
    df["DailyReturn"] = df.groupby("Symbol")["Price"].pct_change()
    df["DailyReturn"] = df["DailyReturn"].replace([np.inf, -np.inf], np.nan).round(6)
    price_cols = ["Open", "High", "Low", "Close", "AdjClose", "Price"]
    df[price_cols] = df[price_cols].round(4)
    return df


# ======================= الرفع بـ MERGE =======================
def upsert(df, table, keys=("Symbol", "TradeDate")):
    stage = f"{table}_Stage"
    df.to_sql(stage, engine, if_exists="replace", index=False, chunksize=1000)
    cols = list(df.columns)
    on = " AND ".join(f"t.[{k}]=s.[{k}]" for k in keys)
    upd = ", ".join(f"t.[{c}]=s.[{c}]" for c in cols if c not in keys)
    ins_c = ",".join(f"[{c}]" for c in cols)
    ins_v = ",".join(f"s.[{c}]" for c in cols)
    with engine.begin() as c:
        c.execute(sa.text(f"""
            MERGE dbo.{table} AS t USING dbo.{stage} AS s ON {on}
            WHEN MATCHED THEN UPDATE SET {upd}
            WHEN NOT MATCHED THEN INSERT ({ins_c}) VALUES ({ins_v});
        """))


price_cols = ["Open", "High", "Low", "Close", "AdjClose", "Price"]
raw[price_cols] = raw[price_cols].round(4)
upsert(raw, "StockPrices")

# آخر 10 أيام قديمة عشان DailyReturn لأول يوم جديد يتحسب صح
old = pd.read_sql(
    """
    SELECT Symbol, Name, TradeDate, [Open], High, Low, [Close], AdjClose, Volume, Price
    FROM dbo.StockPrices
    WHERE TradeDate >= DATEADD(day, -10, CAST(? AS date))
""".replace("?", f"'{start}'"),
    engine,
)
old["TradeDate"] = pd.to_datetime(old["TradeDate"]).dt.date

clean_df = clean(pd.concat([old, raw]).drop_duplicates(["Symbol", "TradeDate"]))
upsert(clean_df, "StockPrices_Clean")

msg = f"Added / Updated {len(raw)} Raw Data {len(clean_df)} Clean Rows"
print(msg)
logging.info(msg)
