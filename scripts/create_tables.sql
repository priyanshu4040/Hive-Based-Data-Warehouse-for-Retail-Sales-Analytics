CREATE DATABASE IF NOT EXISTS retail_dw;
USE retail_dw;

CREATE TABLE IF NOT EXISTS product_dim (
    product_id INT,
    name STRING,
    category STRING,
    price DOUBLE
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ',';

CREATE TABLE IF NOT EXISTS customer_dim (
    customer_id INT,
    name STRING,
    city STRING,
    age INT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ',';

CREATE TABLE IF NOT EXISTS store_dim (
    store_id INT,
    store_name STRING,
    location STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ',';

CREATE TABLE IF NOT EXISTS time_dim (
    date_id INT,
    day INT,
    month INT,
    year INT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ',';

CREATE TABLE IF NOT EXISTS sales_fact (
    sale_id BIGINT,
    product_id INT,
    customer_id INT,
    store_id INT,
    date_id INT,
    quantity INT,
    total_amount DOUBLE
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ',';
