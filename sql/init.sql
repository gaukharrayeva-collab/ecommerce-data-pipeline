
CREATE TABLE IF NOT EXISTS sales (
    order_id INTEGER PRIMARY KEY,
    order_date DATE NOT NULL,
    customer_id INTEGER NOT NULL,
    product VARCHAR(100) NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price NUMERIC(12, 2) NOT NULL,
    city VARCHAR(100) NOT NULL,
    total_price NUMERIC(12, 2) NOT NULL,

    catalog_price NUMERIC(12, 2),
    cost_price NUMERIC(12, 2),
    category VARCHAR(100),
    total_cost NUMERIC(12, 2),
    gross_profit NUMERIC(12, 2),
    profit_margin NUMERIC(10, 2)
);

ALTER TABLE sales
    ADD COLUMN IF NOT EXISTS catalog_price NUMERIC(12, 2),
    ADD COLUMN IF NOT EXISTS cost_price NUMERIC(12, 2),
    ADD COLUMN IF NOT EXISTS category VARCHAR(100),
    ADD COLUMN IF NOT EXISTS total_cost NUMERIC(12, 2),
    ADD COLUMN IF NOT EXISTS gross_profit NUMERIC(12, 2),
    ADD COLUMN IF NOT EXISTS profit_margin NUMERIC(10, 2);
