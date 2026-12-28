SHOW DATABASES;
USE Advanced_Sales_Analytics;

SELECT COUNT(*) FROM Sales;

DESCRIBE Sales;

SELECT
    COUNT(*) AS total_sales,
    SUM(selling_price) AS total_revenue,
    SUM(profit) AS total_profit
FROM Sales;

SELECT
    branch_id,
    COUNT(*) AS total_sales,
    SUM(selling_price) AS total_revenue,
    SUM(profit) AS total_profit
FROM Sales
GROUP BY branch_id
ORDER BY total_profit DESC;

DESCRIBE Customers;

SELECT
    Sales.sale_id,
    Sales.customer_id,
    Customers.customer_name,
    Customers.city,
    Sales.selling_price,
    Sales.profit
FROM Sales
INNER JOIN Customers
    ON Sales.customer_id = Customers.customer_id;
	
SELECT
    Customers.customer_id,
    Customers.customer_name,
    COUNT(Sales.sale_id) AS total_purchases,
    SUM(Sales.profit) AS total_profit
FROM Customers
INNER JOIN Sales
    ON Customers.customer_id = Sales.customer_id
GROUP BY
    Customers.customer_id,
    Customers.customer_name
ORDER BY total_purchases DESC
LIMIT 10;

SELECT
    sale_id,
    selling_price,
    profit
FROM Sales
WHERE profit > (
    SELECT AVG(profit)
    FROM Sales
);

SELECT
    AVG(profit) AS average_profit,
    COUNT(*) AS sales_above_average
FROM Sales
WHERE profit > (
    SELECT AVG(profit)
    FROM Sales
);


WITH AverageProfit AS (
    SELECT AVG(profit) AS avg_profit
    FROM Sales
)
SELECT
    ROUND(AverageProfit.avg_profit, 2) AS average_profit,
    COUNT(*) AS sales_above_average
FROM Sales
CROSS JOIN AverageProfit
WHERE Sales.profit > AverageProfit.avg_profit;


WITH AverageProfit AS (
    SELECT AVG(profit) AS avg_profit
    FROM Sales
)
SELECT
    ROUND(AverageProfit.avg_profit, 2) AS average_profit,
    COUNT(*) AS sales_above_average
FROM Sales
CROSS JOIN AverageProfit
WHERE Sales.profit > AverageProfit.avg_profit
GROUP BY AverageProfit.avg_profit;


USE Advanced_Sales_Analytics;

DESCRIBE Sales;
DESCRIBE Customers;

DESCRIBE Sales;

SELECT
    Sales.sale_id,
    Customers.customer_name,
    Customers.city,
    Sales.sale_date,
    Sales.selling_price,
    Sales.profit
FROM Sales
INNER JOIN Customers
    ON Sales.customer_id = Customers.customer_id
LIMIT 10;

SELECT
    Customers.city,
    COUNT(Sales.sale_id) AS total_sales,
    SUM(Sales.selling_price) AS total_revenue,
    SUM(Sales.profit) AS total_profit
FROM Sales
INNER JOIN Customers
    ON Sales.customer_id = Customers.customer_id
GROUP BY Customers.city
ORDER BY total_profit DESC;

SELECT
    branch_id,
    COUNT(sale_id) AS total_sales,
    SUM(selling_price) AS total_revenue,
    SUM(profit) AS total_profit
FROM Sales
GROUP BY branch_id
ORDER BY total_profit DESC;


SELECT
    sale_id,
    profit
FROM Sales
WHERE profit > (
    SELECT AVG(profit)
    FROM Sales
)
ORDER BY profit DESC
LIMIT 10;

WITH AverageProfit AS (
    SELECT AVG(profit) AS avg_profit
    FROM Sales
)
SELECT
    Sales.sale_id,
    Sales.profit
FROM Sales
CROSS JOIN AverageProfit
WHERE Sales.profit > AverageProfit.avg_profit
ORDER BY Sales.profit DESC
LIMIT 10;

SELECT
    sale_id,
    profit,
    ROUND(AVG(profit) OVER(), 2) AS average_profit
FROM Sales
LIMIT 10;

SELECT
    sale_id,
    profit,
    RANK() OVER(ORDER BY profit DESC) AS sales_rank,
    DENSE_RANK() OVER(ORDER BY profit DESC) AS dense_sales_rank
FROM Sales
ORDER BY profit DESC
LIMIT 15;

SELECT
    DATE_FORMAT(sale_date, '%Y-%m') AS sales_month,
    SUM(selling_price) AS monthly_sales
FROM Sales
GROUP BY DATE_FORMAT(sale_date, '%Y-%m')
ORDER BY sales_month;


WITH MonthlySales AS (
    SELECT
        DATE_FORMAT(sale_date, '%Y-%m') AS sales_month,
        SUM(selling_price) AS monthly_sales
    FROM Sales
    GROUP BY DATE_FORMAT(sale_date, '%Y-%m')
),
SalesComparison AS (
    SELECT
        sales_month,
        monthly_sales,
        LAG(monthly_sales) OVER (
            ORDER BY sales_month
        ) AS previous_month_sales
    FROM MonthlySales
)
SELECT
    sales_month,
    monthly_sales,
    previous_month_sales,
    monthly_sales - previous_month_sales AS sales_difference,
    ROUND(
        (monthly_sales - previous_month_sales)
        / NULLIF(previous_month_sales, 0) * 100,
        2
    ) AS growth_percentage
FROM SalesComparison
ORDER BY sales_month;


WITH MonthlySales AS (
    SELECT
        DATE_FORMAT(sale_date, '%Y-%m') AS sales_month,
        SUM(selling_price) AS monthly_sales
    FROM Sales
    GROUP BY DATE_FORMAT(sale_date, '%Y-%m')
)
SELECT
    sales_month,
    monthly_sales,
    LEAD(monthly_sales) OVER (
        ORDER BY sales_month
    ) AS next_month_sales
FROM MonthlySales
ORDER BY sales_month;


WITH MonthlySales AS (
    SELECT
        DATE_FORMAT(sale_date, '%Y-%m') AS sales_month,
        SUM(selling_price) AS monthly_sales
    FROM Sales
    GROUP BY DATE_FORMAT(sale_date, '%Y-%m')
)
SELECT
    sales_month,
    monthly_sales,
    LEAD(monthly_sales) OVER (
        ORDER BY sales_month
    ) AS next_month_sales
FROM MonthlySales
ORDER BY sales_month;

SHOW FULL TABLES;

WITH MonthlySales AS (
    SELECT
        DATE_FORMAT(sale_date, '%Y-%m') AS sales_month,
        SUM(selling_price) AS monthly_sales
    FROM Sales
    GROUP BY DATE_FORMAT(sale_date, '%Y-%m')
)

SELECT
    sales_month,
    monthly_sales,

    LEAD(monthly_sales) OVER (
        ORDER BY sales_month
    ) AS next_month_sales,

    ROUND(
        (
            LEAD(monthly_sales) OVER (
                ORDER BY sales_month
            ) - monthly_sales
        ) / monthly_sales * 100,
        2
    ) AS growth_percentage

FROM MonthlySales
ORDER BY sales_month;


SELECT
    DATE_FORMAT(sale_date, '%Y-%m') AS sales_month,
    SUM(selling_price) AS monthly_sales
FROM Sales
GROUP BY DATE_FORMAT(sale_date, '%Y-%m')
ORDER BY monthly_sales DESC;

SELECT
    YEAR(sale_date) AS sales_year,
    SUM(selling_price) AS total_sales
FROM Sales
GROUP BY YEAR(sale_date)
ORDER BY sales_year;


WITH YearlySales AS (
    SELECT
        YEAR(sale_date) AS sales_year,
        SUM(selling_price) AS total_sales
    FROM Sales
    GROUP BY YEAR(sale_date)
)
SELECT *
FROM YearlySales;

WITH YearlySales AS (
    SELECT
        YEAR(sale_date) AS sales_year,
        SUM(selling_price) AS total_sales
    FROM Sales
    GROUP BY YEAR(sale_date)
)

SELECT
    sales_year,
    total_sales,
    LAG(total_sales) OVER (
        ORDER BY sales_year
    ) AS previous_year_sales
FROM YearlySales
ORDER BY sales_year;

WITH YearlySales AS (
    SELECT
        YEAR(sale_date) AS sales_year,
        SUM(selling_price) AS total_sales
    FROM Sales
    GROUP BY YEAR(sale_date)
)

SELECT
    sales_year,
    total_sales,
    LAG(total_sales) OVER (
        ORDER BY sales_year
    ) AS previous_year_sales,
    ROUND(
        (
            total_sales - LAG(total_sales) OVER (
                ORDER BY sales_year
            )
        ) / LAG(total_sales) OVER (
            ORDER BY sales_year
        ) * 100,
        2
    ) AS growth_percentage
FROM YearlySales
ORDER BY sales_year;

DESCRIBE Sales;


SELECT
    branch_id,
    COUNT(sale_id) AS total_sales,
    SUM(selling_price) AS total_revenue,
    SUM(profit) AS total_profit
FROM Sales
GROUP BY branch_id
ORDER BY total_profit DESC;

SELECT
    v.product_name,
    COUNT(s.sale_id) AS total_sales,
    SUM(s.selling_price) AS total_revenue,
    SUM(s.profit) AS total_profit,
    ROUND(AVG(s.profit), 2) AS average_profit
FROM Sales s
JOIN Vehicles v
    ON s.vehicle_id = v.vehicle_id
GROUP BY v.product_name
ORDER BY total_sales DESC;

DESCRIBE Inventory;

SELECT
    i.inventory_id,
    v.product_name,
    i.branch_id,
    i.stock_date,
    i.days_in_stock,
    i.status
FROM Inventory i
JOIN Vehicles v
    ON i.vehicle_id = v.vehicle_id
WHERE i.status = 'Available'
ORDER BY i.days_in_stock DESC;

SELECT
    v.product_name,
    COUNT(i.inventory_id) AS available_stock,
    ROUND(AVG(i.days_in_stock), 2) AS average_days,
    MAX(i.days_in_stock) AS max_days,
    SUM(
        CASE
            WHEN i.days_in_stock >= 180 THEN 1
            ELSE 0
        END
    ) AS stock_over_180_days
FROM Inventory i
JOIN Vehicles v
    ON i.vehicle_id = v.vehicle_id
WHERE i.status = 'Available'
GROUP BY v.product_name
ORDER BY average_days DESC;

SELECT
    c.customer_id,
    c.customer_name,
    c.customer_type,
    COUNT(s.sale_id) AS total_purchases,
    SUM(s.selling_price) AS total_spent,
    SUM(s.profit) AS total_profit
FROM Sales s
JOIN Customers c
    ON s.customer_id = c.customer_id
GROUP BY
    c.customer_id,
    c.customer_name,
    c.customer_type
ORDER BY total_spent DESC
LIMIT 10;


SELECT
    v.product_name,
    SUM(s.selling_price) AS total_revenue
FROM Sales s
JOIN Vehicles v
    ON s.vehicle_id = v.vehicle_id
GROUP BY v.product_name
ORDER BY total_revenue DESC;


WITH ProductRevenue AS (
    SELECT
        v.product_name,
        SUM(s.selling_price) AS total_revenue
    FROM Sales s
    JOIN Vehicles v
        ON s.vehicle_id = v.vehicle_id
    GROUP BY v.product_name
)
SELECT
    product_name,
    total_revenue,

    ROUND(
        total_revenue / SUM(total_revenue) OVER() * 100,
        2
    ) AS revenue_percentage,

    ROUND(
        SUM(total_revenue) OVER (
            ORDER BY total_revenue DESC
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        )
        / SUM(total_revenue) OVER() * 100,
        2
    ) AS cumulative_percentage

FROM ProductRevenue
ORDER BY total_revenue DESC;