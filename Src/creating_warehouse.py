import duckdb


con = duckdb.connect("Data/Warehouse/ecommerce.duckdb")


con.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    amount DOUBLE,
    status VARCHAR,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
)
""")


con.execute("""
CREATE TABLE IF NOT EXISTS pipeline_audit (
    run_id INTEGER,
    batch_name VARCHAR,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    rows_read INTEGER,
    rows_inserted INTEGER,
    rows_updated INTEGER,
    rows_skipped INTEGER,
    status VARCHAR
)
""")


print("Warehouse initialized.")

con.close()