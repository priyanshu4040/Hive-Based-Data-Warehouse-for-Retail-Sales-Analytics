USE retail_dw;

-- Total Revenue
SELECT SUM(total_amount) AS total_revenue FROM sales_fact;

-- Total Units Sold
SELECT SUM(quantity) AS total_units_sold FROM sales_fact;

-- Top 10 Products by Revenue
SELECT p.name, SUM(s.total_amount) AS revenue
FROM sales_fact s
JOIN product_dim p ON s.product_id = p.product_id
GROUP BY p.name
ORDER BY revenue DESC
LIMIT 10;

-- Category-wise Sales
SELECT p.category, SUM(s.total_amount) AS revenue
FROM sales_fact s
JOIN product_dim p ON s.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC;

-- Store-wise Sales
SELECT st.store_name, SUM(s.total_amount) AS revenue
FROM sales_fact s
JOIN store_dim st ON s.store_id = st.store_id
GROUP BY st.store_name
ORDER BY revenue DESC;

-- Monthly Sales Trend
SELECT t.month, SUM(s.total_amount) AS revenue
FROM sales_fact s
JOIN time_dim t ON s.date_id = t.date_id
GROUP BY t.month
ORDER BY t.month;

-- Repeat Customers
SELECT c.name, COUNT(*) AS total_orders
FROM sales_fact s
JOIN customer_dim c ON s.customer_id = c.customer_id
GROUP BY c.name
ORDER BY total_orders DESC
LIMIT 10;
