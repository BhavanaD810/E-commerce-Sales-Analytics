SELECT SUM(Sales) AS Total_Sales
FROM sales;

SELECT SUM(Profit) AS Total_Profit
FROM sales;

SELECT
Category,
SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC;

SELECT
Region,
SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC;

SELECT
Customer_Name,
SUM(Sales) AS Revenue
FROM sales
GROUP BY Customer_Name
ORDER BY Revenue DESC
LIMIT 10;

SELECT
Product_Name,
SUM(Sales) AS Sales
FROM sales
GROUP BY Product_Name
ORDER BY Sales DESC
LIMIT 10;

SELECT
MONTH(Order_Date) AS Month,
SUM(Sales) AS Monthly_Sales
FROM sales
GROUP BY MONTH(Order_Date)
ORDER BY Month;

SELECT
Segment,
SUM(Profit) AS Profit
FROM sales
GROUP BY Segment;

SELECT
Category,
AVG(Discount) AS Average_Discount
FROM sales
GROUP BY Category;

SELECT
State,
SUM(Profit) AS Profit
FROM sales
GROUP BY State
ORDER BY Profit DESC
LIMIT 5;