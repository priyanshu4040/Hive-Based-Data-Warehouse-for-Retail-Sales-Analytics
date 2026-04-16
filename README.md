# Hive-Based Data Warehouse for Retail Sales Analytics

## Project Overview
This mini project demonstrates how to build a retail sales data warehouse using Apache Hive in Docker.
The project uses a **star schema** with one fact table and multiple dimension tables to perform sales analytics on large datasets.

## Problem Statement
Build a Hive-based data warehouse for retail sales analytics including:
- Warehouse schema design
- Dataset generation
- Data loading into Hive
- Query optimization
- Business insights using HiveQL

## Technologies Used
- Apache Hive 4.0.1
- Docker
- Python (dataset generation)
- HiveQL / SQL
- CSV datasets

## Schema Design (Star Schema)
### Fact Table
- `sales_fact`

### Dimension Tables
- `product_dim`
- `customer_dim`
- `store_dim`
- `time_dim`

## Example Queries
```sql
SELECT SUM(total_amount) AS total_revenue FROM sales_fact;

SELECT p.category, SUM(s.total_amount) AS revenue
FROM sales_fact s
JOIN product_dim p ON s.product_id = p.product_id
GROUP BY p.category;
```

## How to Run

### Start Hive Container
```bash
docker start hive4
docker exec -it hive4 bash
hive
```

### Load Data
```sql
USE retail_dw;
LOAD DATA INPATH 'file:///tmp/products.csv' INTO TABLE product_dim;
LOAD DATA INPATH 'file:///tmp/products.csv' INTO TABLE product_dim;
LOAD DATA INPATH 'file:///tmp/customers.csv' INTO TABLE customer_dim;
LOAD DATA INPATH 'file:///tmp/stores.csv' INTO TABLE store_dim;
LOAD DATA INPATH 'file:///tmp/time.csv' INTO TABLE time_dim;
LOAD DATA INPATH 'file:///tmp/sales.csv' INTO TABLE sales_fact;

## Key Insights
- Top selling products
- Monthly sales trends
- Store-wise performance
- Category revenue contribution
- Customer purchasing behavior

## Repository Structure
```text
dataset/
scripts/
python/
screenshots/
report/
README.md
```

## Author
Student Mini Project – Big Data Analytics Lab


## Commands to run
docker pull apache/hive:4.0.1

docker run -d -p 10000:10000 -p 10002:10002 --env SERVICE_NAME=hiveserver2 --name hive4 apache/hive:4.0.1

docker start hive4
docker ps


docker exec -it hive4 bash


ls /tmp


hive


!connect jdbc:hive2://localhost:10000/default "" "" ""


USE retail_dw;