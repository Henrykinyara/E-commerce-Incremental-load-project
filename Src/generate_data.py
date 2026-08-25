import pandas as pd
from pathlib import Path


SOURCE_DIR = Path("Data/Source")
SOURCE_DIR.mkdir(parents=True, exist_ok=True)


orders = [
    [1001, 101, 501, 2, 2500, "completed", "2026-08-20 09:15:00", "2026-08-20 09:15:00"],
    [1002, 102, 502, 1, 1800, "pending",   "2026-08-20 10:20:00", "2026-08-20 10:20:00"],
    [1003, 103, 503, 4, 6200, "completed", "2026-08-20 11:05:00", "2026-08-20 11:05:00"],
    [1004, 104, 504, 1, 3200, "completed", "2026-08-20 12:30:00", "2026-08-20 12:30:00"],
    [1005, 105, 505, 3, 4500, "pending",   "2026-08-20 13:45:00", "2026-08-20 13:45:00"],
]


columns = [
    "order_id",
    "customer_id",
    "product_id",
    "quantity",
    "amount",
    "status",
    "created_at",
    "updated_at"
]


df = pd.DataFrame(orders, columns=columns)

df.to_csv(
    SOURCE_DIR / "orders_batch_001.csv",
    index=False
)

print("Batch 001 created.")
print(df)