import duckdb
import pandas as pd
from pathlib import Path
from datetime import datetime


DB_PATH = "Data/Warehouse/ecommerce.duckdb"
SOURCE_DIR = Path("Data/Source")


def load_batch(batch_file):

    # Start database connection
    con = duckdb.connect(DB_PATH)

    started_at = datetime.now()

    # --------------------------------------------------
    # 1. READ SOURCE DATA
    # --------------------------------------------------

    source = pd.read_csv(
        SOURCE_DIR / batch_file,
        parse_dates=["created_at", "updated_at"]
    )

    print(f"\nProcessing: {batch_file}")
    print(f"Rows received: {len(source)}")


    # --------------------------------------------------
    # 2. READ EXISTING RECORDS FROM WAREHOUSE
    # --------------------------------------------------

    existing = con.execute("""
        SELECT
            order_id,
            updated_at
        FROM orders
    """).fetchdf()


    # --------------------------------------------------
    # 3. CREATE LOOKUP
    # --------------------------------------------------

    existing_lookup = {
        row["order_id"]: row["updated_at"]
        for _, row in existing.iterrows()
    }


    # --------------------------------------------------
    # 4. INITIALIZE COUNTERS
    # --------------------------------------------------

    rows_inserted = 0
    rows_updated = 0
    rows_skipped = 0


    # --------------------------------------------------
    # 5. PROCESS EACH SOURCE RECORD
    # --------------------------------------------------

    for _, row in source.iterrows():

        order_id = row["order_id"]

        # ----------------------------------------------
        # CASE 1: NEW RECORD
        # ----------------------------------------------

        if order_id not in existing_lookup:

            print(f"INSERT  → {order_id}")

            con.execute("""
                INSERT INTO orders
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                row["order_id"],
                row["customer_id"],
                row["product_id"],
                row["quantity"],
                row["amount"],
                row["status"],
                row["created_at"],
                row["updated_at"]
            ))

            rows_inserted += 1


        # ----------------------------------------------
        # CASE 2: EXISTING RECORD
        # ----------------------------------------------

        else:

            warehouse_updated_at = existing_lookup[order_id]
            source_updated_at = row["updated_at"]


            # ------------------------------------------
            # UPDATED RECORD
            # ------------------------------------------

            if source_updated_at > warehouse_updated_at:

                print(f"UPDATE  → {order_id}")

                con.execute("""
                    UPDATE orders
                    SET
                        customer_id = ?,
                        product_id = ?,
                        quantity = ?,
                        amount = ?,
                        status = ?,
                        created_at = ?,
                        updated_at = ?
                    WHERE order_id = ?
                """, (
                    row["customer_id"],
                    row["product_id"],
                    row["quantity"],
                    row["amount"],
                    row["status"],
                    row["created_at"],
                    row["updated_at"],
                    row["order_id"]
                ))

                rows_updated += 1


            # ------------------------------------------
            # UNCHANGED RECORD
            # ------------------------------------------

            else:

                print(f"SKIP    → {order_id}")

                rows_skipped += 1


    # --------------------------------------------------
    # 6. CALCULATE COMPLETION TIME
    # --------------------------------------------------

    completed_at = datetime.now()


    # --------------------------------------------------
    # 7. WRITE AUDIT RECORD
    # --------------------------------------------------

    next_run_id = con.execute("""
        SELECT COALESCE(MAX(run_id), 0) + 1
        FROM pipeline_audit
    """).fetchone()[0]


    con.execute("""
        INSERT INTO pipeline_audit
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        next_run_id,
        batch_file,
        started_at,
        completed_at,
        len(source),
        rows_inserted,
        rows_updated,
        rows_skipped,
        "SUCCESS"
    ))


    # --------------------------------------------------
    # 8. PRINT SUMMARY
    # --------------------------------------------------

    print("\n-----------------------------")
    print("LOAD SUMMARY")
    print("-----------------------------")
    print(f"Rows read:      {len(source)}")
    print(f"Rows inserted:  {rows_inserted}")
    print(f"Rows updated:   {rows_updated}")
    print(f"Rows skipped:   {rows_skipped}")
    print("Status:         SUCCESS")
    print("-----------------------------")


    # --------------------------------------------------
    # 9. CLOSE CONNECTION
    # --------------------------------------------------

    con.close()


if __name__ == "__main__":

    load_batch("orders_batch_001.csv")
import duckdb
import pandas as pd
from pathlib import Path
from datetime import datetime


DB_PATH = "Data/Warehouse/ecommerce.duckdb"
SOURCE_DIR = Path("Data/Source")


def load_batch(batch_file):

    # Start database connection
    con = duckdb.connect(DB_PATH)

    started_at = datetime.now()

    # --------------------------------------------------
    # 1. READ SOURCE DATA
    # --------------------------------------------------

    source = pd.read_csv(
        SOURCE_DIR / batch_file,
        parse_dates=["created_at", "updated_at"]
    )

    print(f"\nProcessing: {batch_file}")
    print(f"Rows received: {len(source)}")


    # --------------------------------------------------
    # 2. READ EXISTING RECORDS FROM WAREHOUSE
    # --------------------------------------------------

    existing = con.execute("""
        SELECT
            order_id,
            updated_at
        FROM orders
    """).fetchdf()


    # --------------------------------------------------
    # 3. CREATE LOOKUP
    # --------------------------------------------------

    existing_lookup = {
        row["order_id"]: row["updated_at"]
        for _, row in existing.iterrows()
    }


    # --------------------------------------------------
    # 4. INITIALIZE COUNTERS
    # --------------------------------------------------

    rows_inserted = 0
    rows_updated = 0
    rows_skipped = 0


    # --------------------------------------------------
    # 5. PROCESS EACH SOURCE RECORD
    # --------------------------------------------------

    for _, row in source.iterrows():

        order_id = row["order_id"]

        # ----------------------------------------------
        # CASE 1: NEW RECORD
        # ----------------------------------------------

        if order_id not in existing_lookup:

            print(f"INSERT  → {order_id}")

            con.execute("""
                INSERT INTO orders
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                row["order_id"],
                row["customer_id"],
                row["product_id"],
                row["quantity"],
                row["amount"],
                row["status"],
                row["created_at"],
                row["updated_at"]
            ))

            rows_inserted += 1


        # ----------------------------------------------
        # CASE 2: EXISTING RECORD
        # ----------------------------------------------

        else:

            warehouse_updated_at = existing_lookup[order_id]
            source_updated_at = row["updated_at"]


            # ------------------------------------------
            # UPDATED RECORD
            # ------------------------------------------

            if source_updated_at > warehouse_updated_at:

                print(f"UPDATE  → {order_id}")

                con.execute("""
                    UPDATE orders
                    SET
                        customer_id = ?,
                        product_id = ?,
                        quantity = ?,
                        amount = ?,
                        status = ?,
                        created_at = ?,
                        updated_at = ?
                    WHERE order_id = ?
                """, (
                    row["customer_id"],
                    row["product_id"],
                    row["quantity"],
                    row["amount"],
                    row["status"],
                    row["created_at"],
                    row["updated_at"],
                    row["order_id"]
                ))

                rows_updated += 1


            # ------------------------------------------
            # UNCHANGED RECORD
            # ------------------------------------------

            else:

                print(f"SKIP    → {order_id}")

                rows_skipped += 1


    # --------------------------------------------------
    # 6. CALCULATE COMPLETION TIME
    # --------------------------------------------------

    completed_at = datetime.now()


    # --------------------------------------------------
    # 7. WRITE AUDIT RECORD
    # --------------------------------------------------

    next_run_id = con.execute("""
        SELECT COALESCE(MAX(run_id), 0) + 1
        FROM pipeline_audit
    """).fetchone()[0]


    con.execute("""
        INSERT INTO pipeline_audit
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        next_run_id,
        batch_file,
        started_at,
        completed_at,
        len(source),
        rows_inserted,
        rows_updated,
        rows_skipped,
        "SUCCESS"
    ))


    # --------------------------------------------------
    # 8. PRINT SUMMARY
    # --------------------------------------------------

    print("\n-----------------------------")
    print("LOAD SUMMARY")
    print("-----------------------------")
    print(f"Rows read:      {len(source)}")
    print(f"Rows inserted:  {rows_inserted}")
    print(f"Rows updated:   {rows_updated}")
    print(f"Rows skipped:   {rows_skipped}")
    print("Status:         SUCCESS")
    print("-----------------------------")


    # --------------------------------------------------
    # 9. CLOSE CONNECTION
    # --------------------------------------------------

    con.close()


if __name__ == "__main__":

    load_batch("orders_batch_001.csv")