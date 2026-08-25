# Incremental E-Commerce Data Pipeline

## Overview

This project implements an **incremental ETL pipeline** for processing e-commerce order data.

Instead of reloading the entire source dataset on every pipeline execution, the pipeline compares incoming records against the existing warehouse data and determines whether each record should be:

* **Inserted** — new record
* **Updated** — existing record with newer data
* **Skipped** — existing record with no changes

The pipeline also maintains an audit table that records the results of each pipeline execution.

---

## Architecture

```text
              Source CSV
                  │
                  ▼
          ┌───────────────┐
          │ Python Loader │
          └───────┬───────┘
                  │
                  ▼
          Compare with
          existing data
                  │
        ┌─────────┼─────────┐
        ▼         ▼         ▼
      NEW      UPDATED   UNCHANGED
        │         │         │
        ▼         ▼         │
     INSERT     UPDATE      │
        │         │         │
        └─────────┴─────────┘
                  │
                  ▼
             DuckDB
                  │
                  ▼
            Audit Table
```

---

## Technologies

* **Python** — Pipeline development
* **Pandas** — Reading and processing source data
* **DuckDB** — Analytical database and warehouse
* **SQL** — Data manipulation and querying
* **CSV** — Simulated source-system data
* **Git/GitHub** — Version control

---

## Project Structure

```text
Incremental-Ecommerce/
│
├── Data/
│   ├── Source/
│   │   ├── orders_batch_001.csv
│   │   └── orders_batch_002.csv
│   │
│   └── Warehouse/
│       └── ecommerce.duckdb
│
├── Src/
│   ├── generate_data.py
│   ├── create_warehouse.py
│   ├── incremental_load.py
│   └── check_warehouse.py
│
├── Sql/
│
├── Tests/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Source Data

The project simulates an e-commerce system delivering order data in batches.

Each order contains:

```text
order_id
customer_id
product_id
quantity
amount
status
created_at
updated_at
```

Example:

```text
order_id | customer_id | product_id | quantity | amount | status
1001     | 101         | 501         | 2        | 2500   | completed
1002     | 102         | 502         | 1        | 1800   | pending
```

Two source batches are generated to simulate changes arriving from the source system.

---

## Incremental Loading Logic

The pipeline compares each incoming order with the existing warehouse using `order_id` and `updated_at`.

### New records

If an `order_id` does not exist in the warehouse:

```text
NEW → INSERT
```

### Updated records

If the order already exists but the incoming `updated_at` timestamp is newer:

```text
UPDATED → UPDATE
```

### Unchanged records

If the order already exists and the incoming timestamp is not newer:

```text
UNCHANGED → SKIP
```

This prevents unnecessary reprocessing of existing data.

---

## Example

### Initial warehouse

```text
1001
1002
1003
1004
1005
```

### Incoming batch

```text
1001 → unchanged
1002 → updated
1003 → unchanged
1006 → new
1007 → new
```

The pipeline therefore performs:

```text
INSERTS  = 2
UPDATES  = 1
SKIPPED  = 2
```

Resulting warehouse:

```text
1001
1002  ← updated
1003
1004
1005
1006  ← inserted
1007  ← inserted
```

---

## Audit Logging

The pipeline records execution statistics in the `pipeline_audit` table.

The audit information includes:

```text
run_id
batch_name
started_at
completed_at
rows_read
rows_inserted
rows_updated
rows_skipped
status
```

Example:

```text
Rows read:      5
Rows inserted:  2
Rows updated:   1
Rows skipped:   2
Status:         SUCCESS
```

This provides basic observability into pipeline execution.

---

## How to Run

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Incremental-Ecommerce
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate the source data

```bash
python Src/generate_data.py
```

### 5. Initialize the warehouse

```bash
python Src/create_warehouse.py
```

### 6. Run the incremental loader

The loader can be configured to process the desired source batch:

```python
load_batch("orders_batch_002.csv")
```

Then run:

```bash
python Src/incremental_load.py
```

### 7. Check the warehouse

```bash
python Src/check_warehouse.py
```

---

## Engineering Concepts Demonstrated

This project demonstrates:

* Incremental ETL
* Insert/update/skip logic
* Change detection
* Timestamp-based incremental processing
* Upsert patterns
* Deduplication concepts
* Audit logging
* Pipeline observability
* SQL data manipulation
* Python data processing
* DuckDB
* Reproducible data pipelines

---

## Future Improvements

Potential extensions include:

* Implement a true watermark-based incremental strategy
* Add transaction handling and rollback
* Add data-quality validation
* Add duplicate-record handling
* Add structured logging
* Add automated tests
* Process multiple batches automatically
* Add error auditing
* Implement SCD Type 2 for customer data
* Orchestrate the pipeline using Apache Airflow
* Store the source data as Parquet
* Add CI/CD with GitHub Actions

---

## Key Takeaway

The project demonstrates a fundamental data-engineering principle:

> **Process only the data that is new or has changed rather than reprocessing the entire dataset.**

The current implementation uses:

```text
Python + Pandas + DuckDB + SQL
```

to simulate a production-style incremental data pipeline.
