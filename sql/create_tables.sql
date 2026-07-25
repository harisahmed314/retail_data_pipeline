CREATE TABLE fact_sales (
    order_id BIGINT PRIMARY KEY,
    order_date TIMESTAMP,
    product VARCHAR(255),
    product_ean VARCHAR(50),
    category VARCHAR(100),
    purchase_address TEXT,
    quantity_ordered INT,
    price_each NUMERIC(10,2),
    cost_price NUMERIC(10,2),
    turnover NUMERIC(12,2),
    margin NUMERIC(12,2),
    profit NUMERIC(12,2)
);