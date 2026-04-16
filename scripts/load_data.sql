USE retail_dw;

LOAD DATA INPATH 'file:///tmp/products.csv' INTO TABLE product_dim;
LOAD DATA INPATH 'file:///tmp/customers.csv' INTO TABLE customer_dim;
LOAD DATA INPATH 'file:///tmp/stores.csv' INTO TABLE store_dim;
LOAD DATA INPATH 'file:///tmp/time.csv' INTO TABLE time_dim;
LOAD DATA INPATH 'file:///tmp/sales.csv' INTO TABLE sales_fact;
