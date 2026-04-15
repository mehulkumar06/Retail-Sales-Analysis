-- ============================================
-- Retail Sales SQL Analysis Queries
-- ============================================

-- 1️⃣ Total Sales
SELECT SUM(Sales) AS Total_Sales
FROM orders;

-- 2️⃣ Total Profit
SELECT SUM(Profit) AS Total_Profit
FROM orders;

-- 3️⃣ Sales by Category
SELECT 
    Category,
    SUM(Sales) AS Total_Sales
FROM orders
GROUP BY Category
ORDER BY Total_Sales DESC;

-- 4️⃣ Profit by Region
SELECT 
    Region,
    SUM(Profit) AS Total_Profit
FROM orders
GROUP BY Region
ORDER BY Total_Profit DESC;

-- 5️⃣ Top 10 Products by Sales
SELECT 
    Product_Name,
    SUM(Sales) AS Total_Sales
FROM orders
GROUP BY Product_Name
ORDER BY Total_Sales DESC
LIMIT 10;

-- 6️⃣ Monthly Sales Trend
SELECT 
    MONTH(Order_Date) AS Month_Number,
    SUM(Sales) AS Total_Sales
FROM orders
GROUP BY Month_Number
ORDER BY Month_Number;