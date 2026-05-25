-- ====================================================================
-- PROJECT: Sales Data Analysis Dashboard
-- DESCRIPTION: Analytical SQL Queries for Sales, Profit, and Customer Insights
-- DATABASE DIALECT: MySQL / Standard SQL
-- ====================================================================

-- 1. Executive Summary KPIs (Total Sales, Profit, Margin, Order Count)
SELECT 
    ROUND(SUM(Sales), 2) AS Total_Revenue,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Overall_Profit_Margin_Pct,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    ROUND(SUM(Sales) / COUNT(DISTINCT Order_ID), 2) AS Average_Order_Value
FROM sales_data;


-- 2. Monthly Trend of Sales, Profit, and Running Totals (Window Functions)
WITH MonthlySales AS (
    SELECT 
        DATE_FORMAT(Order_Date, '%Y-%m') AS Order_Month,
        ROUND(SUM(Sales), 2) AS Monthly_Sales,
        ROUND(SUM(Profit), 2) AS Monthly_Profit
    FROM sales_data
    GROUP BY DATE_FORMAT(Order_Date, '%Y-%m')
)
SELECT 
    Order_Month,
    Monthly_Sales,
    Monthly_Profit,
    ROUND(SUM(Monthly_Sales) OVER (ORDER BY Order_Month), 2) AS Running_Total_Sales,
    ROUND(SUM(Monthly_Profit) OVER (ORDER BY Order_Month), 2) AS Running_Total_Profit
FROM MonthlySales
ORDER BY Order_Month;


-- 3. Top-Performing Products by Category (Window Rank Function)
WITH ProductPerformance AS (
    SELECT 
        Category,
        Product_Name,
        ROUND(SUM(Sales), 2) AS Total_Product_Sales,
        SUM(Quantity) AS Total_Qty_Sold,
        ROUND(SUM(Profit), 2) AS Total_Product_Profit
    FROM sales_data
    GROUP BY Category, Product_Name
),
RankedProducts AS (
    SELECT 
        Category,
        Product_Name,
        Total_Product_Sales,
        Total_Qty_Sold,
        Total_Product_Profit,
        DENSE_RANK() OVER (PARTITION BY Category ORDER BY Total_Product_Sales DESC) AS Product_Sales_Rank
    FROM ProductPerformance
)
SELECT 
    Category,
    Product_Sales_Rank,
    Product_Name,
    Total_Product_Sales,
    Total_Qty_Sold,
    Total_Product_Profit
FROM RankedProducts
WHERE Product_Sales_Rank <= 5
ORDER BY Category, Product_Sales_Rank;


-- 4. Customer Segmentation and Lifetime Value (LTV)
SELECT 
    Customer_ID,
    Customer_Name,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Customer_LTV,
    ROUND(SUM(Profit), 2) AS Customer_Total_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Customer_Profit_Margin_Pct,
    CASE 
        WHEN SUM(Sales) >= 5000 THEN 'Platinum Customer'
        WHEN SUM(Sales) >= 2000 AND SUM(Sales) < 5000 THEN 'Gold Customer'
        WHEN SUM(Sales) >= 500 AND SUM(Sales) < 2000 THEN 'Silver Customer'
        ELSE 'Bronze Customer'
    END AS Customer_Segment
FROM sales_data
GROUP BY Customer_ID, Customer_Name
ORDER BY Customer_LTV DESC
LIMIT 20;


-- 5. Underperforming States/Regions (Profit Margin < 10% or negative Profit)
SELECT 
    Region,
    State,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin_Pct
FROM sales_data
GROUP BY Region, State
HAVING Total_Profit < 0 OR Profit_Margin_Pct < 10.0
ORDER BY Total_Profit ASC;
