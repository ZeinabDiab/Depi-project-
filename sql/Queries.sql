--Market overview
SELECT TOP 1
    TradeDate,
    TotalStocks,
    Advancers,
    Decliners,
    Unchanged,
    TotalVolume,
    TotalValue,
    AvgDailyReturn
FROM MarketDaily
ORDER BY TradeDate DESC;

--TOP 10 Gainers
SELECT TOP 10
    Symbol,
    Name,
    Price,
    DailyReturn,
    Volume,
    TradedValue
FROM Latest
WHERE IsActive = 1
  AND Volume > 0
ORDER BY DailyReturn DESC;

--TOP 10 Losers
SELECT TOP 10
    Symbol,
    Name,
    Price,
    DailyReturn,
    Volume,
    TradedValue
FROM Latest
WHERE IsActive = 1
  AND Volume > 0
ORDER BY DailyReturn ASC;

--Most Active Stocks
SELECT TOP 10
    Symbol,
    Name,
    Price,
    Volume,
    TradedValue,
    DailyReturn
FROM Latest
WHERE IsActive = 1
ORDER BY TradedValue DESC;

--Monthly stock Analysis
SELECT
    Symbol,
    Name,
    MonthStart,
    AvgPrice,
    MonthlyHigh,
    MonthlyLow,
    TotalVolume,
    TotalValue,
    TradingDays
FROM MonthlySummary
ORDER BY Symbol, MonthStart;

--Historical Stock performance
SELECT
    Symbol,
    Name,
    TradeDate,
    Price,
    DailyReturn,
    Volume,
    TradedValue
FROM StockMetrics
ORDER BY Symbol, TradeDate;

--Stock Details
SELECT
    Symbol,
    Name,
    TradeDate,
    Price,
    [Close],
    High,
    Low,
    Volume,
    DailyReturn,
    TradedValue,
    IsActive
FROM Latest
ORDER BY TradedValue DESC;