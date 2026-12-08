
import os
import duckdb
import pandas as pd

RAW_DIR = os.path.join("data", "raw")
DB_PATH = os.path.join("data", "processed", "airbnb.duckdb")

FILES = {
    "listings": "Listings.csv",
    "reviews": "Reviews.csv",
    "listings_dict": "Listings_data_dictionary(1).csv",
    "reviews_dict": "Reviews_data_dictionary(1).csv",
}


def load_csv(con, path, table):
    """Load one CSV into a DuckDB table. Falls back to pandas if DuckDB
    chokes on the file encoding, which happens with this dataset."""
    try:
        con.execute(
            f"""
            CREATE OR REPLACE TABLE {table} AS
            SELECT * FROM read_csv_auto(?, header = true, sample_size = -1)
            """,
            [path],
        )
        print(f"  loaded {table} with DuckDB")
    except Exception as err:
        print(f"  DuckDB could not read it directly: {err}")
        print(f"  retrying with pandas and latin-1 encoding")
        frame = pd.read_csv(path, encoding="latin-1", low_memory=False)
        con.register("staging", frame)
        con.execute(f"CREATE OR REPLACE TABLE {table} AS SELECT * FROM staging")
        con.unregister("staging")
        print(f"  loaded {table} with pandas")


def main():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    missing = [f for f in FILES.values() if not os.path.exists(os.path.join(RAW_DIR, f))]
    if missing:
        print("These files are not in data/raw/ :")
        for f in missing:
            print("   ", f)
        print("Put them there and run this again.")
        return

    con = duckdb.connect(DB_PATH)

    for table, filename in FILES.items():
        path = os.path.join(RAW_DIR, filename)
        print(f"\n{filename}")
        load_csv(con, path, table)

    # The review date arrives as text. Cast it so date maths works later.
    try:
        con.execute("ALTER TABLE reviews ALTER COLUMN date TYPE DATE")
        print("\nreviews.date cast to DATE")
    except Exception as err:
        print(f"\nCould not cast reviews.date to DATE: {err}")
        print("Check the date format in the file before going further.")

    print("\nRow counts")
    for table in FILES:
        n = con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
        cols = len(con.execute(f"DESCRIBE {table}").fetchall())
        print(f"  {table:16s} {n:>10,} rows   {cols:>3} columns")

    print("\nExpected from the assignment brief:")
    print("  listings          279,712 rows    33 columns")
    print("  reviews         5,373,143 rows     4 columns")
    print("\nIf your numbers differ, stop and find out why before continuing.")

    con.close()
    print(f"\nDatabase written to {DB_PATH}")


if __name__ == "__main__":
    main()