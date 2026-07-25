SELECT SUM(turnover) AS total_revenue
FROM fact_sales;
SELECT SUM(profit) AS total_profit
FROM fact_sales;
SELECT
    product,
    SUM(turnover) AS revenue
FROM fact_sales
GROUP BY product
ORDER BY revenue DESC
LIMIT 10;
SELECT
    category,
    SUM(turnover) AS revenue
FROM fact_sales
GROUP BY category
ORDER BY revenue DESC;
SELECT
    DATE_TRUNC('month', order_date) AS month,
    SUM(turnover) AS revenue
FROM fact_sales
GROUP BY month
ORDER BY month;
SELECT
    purchase_address,
    SUM(turnover) AS revenue
FROM fact_sales
GROUP BY purchase_address
ORDER BY revenue DESC
LIMIT 10;
