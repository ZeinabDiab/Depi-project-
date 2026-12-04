--VIWE يعرض صف واحد لكل سهم نستخدمه للفلاتر
CREATE OR ALTER VIEW DimSymbol AS
SELECT Symbol, MAX(Name) AS Name
FROM dbo.StockPrices_Clean
GROUP BY Symbol;

--VIEW يعرض بيانات كل الاسهم نستخدمه لتحليل تغير الاسعار وحجم وقيمة التداول ومقارنة اداء الاسهم
CREATE OR ALTER VIEW StockMetrics AS
SELECT
    Symbol,
    Name,
    TradeDate,
    [Open],
    [Close],
    AdjClose,
    Price,
    High,
    Low,
    Volume,
    DailyReturn,
    [Close] * Volume AS TradedValue
FROM dbo.StockPrices_Clean;

--VIEW يعرض احدث بيانات لكل سهم لمقارنة الاسعار وحجم التداول ومعرفة الاسهم النشطة
CREATE OR ALTER VIEW Latest AS
SELECT
    S.Symbol,
    S.Name,
    S.TradeDate,
    S.Price,
    S.[Close],
    S.High,
    S.Low,
    S.Volume,
    S.DailyReturn,
    S.TradedValue,
    CASE
        WHEN S.TradeDate >= DATEADD(DAY, -7, M.LastDate)
        THEN 1
        ELSE 0
    END AS IsActive
FROM StockMetrics S
CROSS JOIN (
    SELECT MAX(TradeDate) AS LastDate
    FROM StockMetrics
) M
WHERE S.TradeDate = (
    SELECT MAX(S2.TradeDate)
    FROM StockMetrics S2
    WHERE S2.Symbol = S.Symbol
);

--VIEW يعرض ملخص لحركة السوق يوميا لمعرفة اتجاه السوق وحجم التداول ونسبة الاسهم المرتفعة والمنخفضة
CREATE OR ALTER VIEW MarketDaily AS
SELECT
    TradeDate,
    COUNT(DISTINCT Symbol) AS TotalStocks,
    SUM(CASE WHEN DailyReturn > 0 THEN 1 ELSE 0 END) AS Advancers,
    SUM(CASE WHEN DailyReturn < 0 THEN 1 ELSE 0 END) AS Decliners,
    SUM(CASE WHEN DailyReturn = 0 THEN 1 ELSE 0 END) AS Unchanged,
    SUM(Volume) AS TotalVolume,
    SUM(TradedValue) AS TotalValue,
    AVG(DailyReturn) AS AvgDailyReturn
FROM StockMetrics
GROUP BY TradeDate;

--VIEWيعرض ملخص تداول الاسهم شهريا لمقارنة الاسعار وحجم وقيمة التداول ومعرفة اتجاه الاداء عبر الشهور 
CREATE OR ALTER VIEW MonthlySummary AS
SELECT
    Symbol,
    Name,
    DATEFROMPARTS(YEAR(TradeDate), MONTH(TradeDate), 1) AS MonthStart,
    AVG(Price) AS AvgPrice,
    MAX(High) AS MonthlyHigh,
    MIN(Low) AS MonthlyLow,
    SUM(Volume) AS TotalVolume,
    SUM(TradedValue) AS TotalValue,
    COUNT(*) AS TradingDays
FROM StockMetrics
GROUP BY
    Symbol,
    Name,
    YEAR(TradeDate),
    MONTH(TradeDate);
