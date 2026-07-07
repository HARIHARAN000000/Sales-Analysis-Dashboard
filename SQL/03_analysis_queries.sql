-- ==========================================
-- File: 03_analysis_queries.sql
-- Project: Sales Analysis Dashboard
-- ==========================================

USE sales_analysis;

-- ==========================================
-- BASIC SQL QUERIES
-- ==========================================

-- 1. View First 10 Records
SELECT * FROM sales
LIMIT 10;

-- 2. Total Number of Records
SELECT COUNT(*) AS Total_Records
FROM sales;

-- 3. Table Structure
DESCRIBE sales;

-- 4. Total Sales
SELECT
    SUM(Sales) AS Total_Sales
FROM sales;

-- 5. Total Profit
SELECT
    SUM(Profit) AS Total_Profit
FROM sales;

-- 6. Total Orders
SELECT
    COUNT(Order_ID) AS Total_Orders
FROM sales;

-- 7. Average Sales
SELECT
    ROUND(AVG(Sales),2) AS Average_Sales
FROM sales;

-- 8. Highest Sale
SELECT
    MAX(Sales) AS Highest_Sale
FROM sales;

-- 9. Lowest Sale
SELECT
    MIN(Sales) AS Lowest_Sale
FROM sales;

-- 10. Total Quantity Sold
SELECT
    SUM(Quantity) AS Total_Quantity
FROM sales;

-- ==========================================
-- SECTION 2 : GROUP BY & BUSINESS ANALYSIS
-- ==========================================

-- 11. Sales by Category
SELECT
    Category,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC;

-- 12. Profit by Category
SELECT
    Category,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Category
ORDER BY Total_Profit DESC;

-- 13. Sales by Region
SELECT
    Region,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC;

-- 14. Profit by Region
SELECT
    Region,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Region
ORDER BY Total_Profit DESC;

-- 15. Sales by State
SELECT
    State,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY State
ORDER BY Total_Sales DESC;

-- 16. Top 10 Customers by Sales
SELECT
    Customer_Name,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Customer_Name
ORDER BY Total_Sales DESC
LIMIT 10;

-- 17. Top 10 Products by Sales
SELECT
    Product_Name,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Product_Name
ORDER BY Total_Sales DESC
LIMIT 10;

-- 18. Top 5 Products by Quantity Sold
SELECT
    Product_Name,
    SUM(Quantity) AS Total_Quantity
FROM sales
GROUP BY Product_Name
ORDER BY Total_Quantity DESC
LIMIT 5;

-- 19. Average Profit by Category
SELECT
    Category,
    ROUND(AVG(Profit),2) AS Average_Profit
FROM sales
GROUP BY Category
ORDER BY Average_Profit DESC;

-- 20. Total Orders by Region
SELECT
    Region,
    COUNT(Order_ID) AS Total_Orders
FROM sales
GROUP BY Region
ORDER BY Total_Orders DESC;


-- ==========================================
-- SECTION 3 : FILTERING & SEARCHING
-- ==========================================

-- 21. Technology Category Products
SELECT *
FROM sales
WHERE Category = 'Technology';

-- 22. Furniture Products with Sales Greater Than 10000
SELECT *
FROM sales
WHERE Category = 'Furniture'
AND Sales > 10000;

-- 23. Orders from South Region
SELECT *
FROM sales
WHERE Region = 'South';

-- 24. Orders from South or West Region
SELECT *
FROM sales
WHERE Region IN ('South','West');

-- 25. Sales Between 5000 and 20000
SELECT *
FROM sales
WHERE Sales BETWEEN 5000 AND 20000;

-- 26. Customer Name Starts with 'R'
SELECT *
FROM sales
WHERE Customer_Name LIKE 'R%';

-- 27. Product Name Contains 'Chair'
SELECT *
FROM sales
WHERE Product_Name LIKE '%Chair%';

-- 28. Distinct Categories
SELECT DISTINCT Category
FROM sales;

-- 29. Distinct Regions
SELECT DISTINCT Region
FROM sales;

-- 30. Top 10 Most Profitable Orders
SELECT
    Order_ID,
    Customer_Name,
    Sales,
    Profit
FROM sales
ORDER BY Profit DESC
LIMIT 10;

-- ==========================================
-- SECTION 4 : ADVANCED SQL
-- ==========================================

-- 31. Monthly Sales Trend
SELECT
    MONTH(Order_Date) AS Month,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY MONTH(Order_Date)
ORDER BY Month;

-- 32. Monthly Profit Trend
SELECT
    MONTH(Order_Date) AS Month,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY MONTH(Order_Date)
ORDER BY Month;

-- 33. Yearly Sales
SELECT
    YEAR(Order_Date) AS Year,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY YEAR(Order_Date);

-- 34. Top 5 Customers by Sales
SELECT
    Customer_Name,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Customer_Name
ORDER BY Total_Sales DESC
LIMIT 5;

-- 35. Top 5 Products by Quantity Sold
SELECT
    Product_Name,
    SUM(Quantity) AS Total_Quantity
FROM sales
GROUP BY Product_Name
ORDER BY Total_Quantity DESC
LIMIT 5;

-- 36. Categories with Sales Greater Than 500000
SELECT
    Category,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Category
HAVING SUM(Sales) > 500000;

-- 37. Sales Performance using CASE
SELECT
    Order_ID,
    Sales,
    CASE
        WHEN Sales >= 30000 THEN 'High'
        WHEN Sales >= 10000 THEN 'Medium'
        ELSE 'Low'
    END AS Sales_Level
FROM sales;

-- 38. Rank Products by Sales
SELECT
    Product_Name,
    SUM(Sales) AS Total_Sales,
    RANK() OVER(ORDER BY SUM(Sales) DESC) AS Sales_Rank
FROM sales
GROUP BY Product_Name;

-- 39. Dense Rank Products
SELECT
    Product_Name,
    SUM(Sales) AS Total_Sales,
    DENSE_RANK() OVER(ORDER BY SUM(Sales) DESC) AS Dense_Ranks
FROM sales
GROUP BY Product_Name;

-- 40. Row Number for Customer Sales
SELECT
    Customer_Name,
    Sales,
    ROW_NUMBER() OVER(ORDER BY Sales DESC) AS Row_Num
FROM sales;

-- 41. CTE - Region Sales
WITH RegionSales AS
(
    SELECT
        Region,
        SUM(Sales) AS Total_Sales
    FROM sales
    GROUP BY Region
)
SELECT *
FROM RegionSales
ORDER BY Total_Sales DESC;

-- 42. Create View
CREATE OR REPLACE VIEW vw_region_sales AS
SELECT
    Region,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Region;

-- View Result
SELECT *
FROM vw_region_sales;

-- 43. Most Profitable Region
SELECT
    Region,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Region
ORDER BY Total_Profit DESC
LIMIT 1;

-- 44. Best Selling Category
SELECT
    Category,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC
LIMIT 1;

-- 45. Average Discount by Category
SELECT
    Category,
    ROUND(AVG(Discount),2) AS Average_Discount
FROM sales
GROUP BY Category;