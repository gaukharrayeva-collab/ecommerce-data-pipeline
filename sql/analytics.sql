-- E-commerce Data Analytics

-- 1. Total orders
SELECT COUNT(*) AS total_orders
FROM sales;

-- 2. Total revenue
SELECT SUM(total_price) AS total_revenue
FROM sales;

-- 3. Revenue by city
SELECT city, SUM(total_price) AS revenue
FROM sales
GROUP BY city
ORDER BY revenue DESC;

-- 4. Revenue by product
SELECT
    product,
    SUM(quantity) AS total_quantity,
    SUM(total_price) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;

-- 5. Average order value
SELECT ROUND(AVG(total_price), 2) AS average_order_value
FROM sales;