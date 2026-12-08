
import os
import duckdb

DB_PATH = os.path.join("data", "processed", "airbnb.duckdb")
OUT_DIR = os.path.join("data", "processed", "powerbi")

PRICE_NUM = """
TRY_CAST(REPLACE(REPLACE(CAST(price AS VARCHAR), '$', ''), ',', '') AS DOUBLE)
"""


def export(con, table, filename):
    path = os.path.join(OUT_DIR, filename)
    con.execute(f"COPY {table} TO '{path}' (HEADER, DELIMITER ',')")
    n = con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
    print(f"  {filename:28s} {n:>9,} rows")


def main():
    if not os.path.exists(DB_PATH):
        print(f"No database at {DB_PATH}. Run scripts/01_load.py first.")
        return

    os.makedirs(OUT_DIR, exist_ok=True)
    con = duckdb.connect(DB_PATH)

    print("Building cleaned listings table")
    con.execute(
        f"""
        CREATE OR REPLACE TABLE listings_clean AS
        SELECT *,
               {PRICE_NUM} AS price_num,
               CASE WHEN {PRICE_NUM} > 0 THEN TRUE ELSE FALSE END AS price_valid
        FROM listings
        """
    )
    # Every listing is kept. price_valid flags the ones safe to use in
    # pricing visuals, so listing counts stay correct on every page.

    print("Aggregating reviews per listing")
    con.execute(
        """
        CREATE OR REPLACE TABLE review_counts AS
        SELECT listing_id,
               count(*) AS review_count,
               count(DISTINCT reviewer_id) AS distinct_reviewers,
               min(date) AS first_review,
               max(date) AS last_review
        FROM reviews
        GROUP BY listing_id
        """
    )

    print("Aggregating review activity by city and month")
    con.execute(
        """
        CREATE OR REPLACE TABLE review_activity AS
        SELECT l.city,
               l.room_type,
               date_trunc('month', r.date) AS review_month,
               count(*) AS reviews
        FROM reviews r
        JOIN listings l ON r.listing_id = l.listing_id
        GROUP BY 1, 2, 3
        """
    )

    print("Building the date table")
    con.execute(
        """
        CREATE OR REPLACE TABLE dim_date AS
        WITH bounds AS (SELECT min(date) AS lo, max(date) AS hi FROM reviews)
        SELECT d AS date,
               year(d) AS year,
               quarter(d) AS quarter,
               month(d) AS month_number,
               monthname(d) AS month_name,
               date_trunc('month', d) AS month_start
        FROM bounds,
             UNNEST(generate_series(
                 date_trunc('year', bounds.lo),
                 date_trunc('year', bounds.hi) + INTERVAL 1 YEAR - INTERVAL 1 DAY,
                 INTERVAL 1 DAY)) AS t(d)
        """
    )

    print("Writing the city to currency template")
    con.execute(
        """
        CREATE OR REPLACE TABLE city_currency AS
        SELECT DISTINCT city,
               CAST(NULL AS VARCHAR) AS currency_code,
               CAST(NULL AS VARCHAR) AS currency_name,
               CAST(NULL AS DOUBLE)  AS rate_to_usd,
               CAST(NULL AS VARCHAR) AS rate_source,
               CAST(NULL AS DATE)    AS rate_date
        FROM listings
        ORDER BY city
        """
    )

    print("\nExporting to CSV")
    export(con, "listings_clean", "listings_clean.csv")
    export(con, "review_counts", "review_counts.csv")
    export(con, "review_activity", "review_activity.csv")
    export(con, "dim_date", "dim_date.csv")
    export(con, "city_currency", "city_currency.csv")

    print("\nValidation numbers. Write these down, you will check them")
    print("against the dashboard later.")
    checks = [
        ("Total listings", "SELECT count(*) FROM listings_clean"),
        ("Distinct listing ids", "SELECT count(DISTINCT listing_id) FROM listings_clean"),
        ("Total review records", "SELECT count(*) FROM reviews"),
        ("Reviews via aggregate", "SELECT sum(review_count) FROM review_counts"),
        ("Reviews via activity", "SELECT sum(reviews) FROM review_activity"),
        ("Cities", "SELECT count(DISTINCT city) FROM listings_clean"),
        ("Listings with valid price", "SELECT count(*) FROM listings_clean WHERE price_valid"),
        ("Distinct hosts", "SELECT count(DISTINCT host_id) FROM listings_clean"),
    ]
    for label, sql in checks:
        try:
            value = con.execute(sql).fetchone()[0]
            print(f"  {label:28s} {value:>12,}")
        except Exception as err:
            print(f"  {label:28s} could not run: {err}")

    con.close()

    print(f"\nFiles are in {OUT_DIR}")
    print("\nNext:")
    print("  1. Open data/processed/powerbi/city_currency.csv and fill in the")
    print("     currency for each city. Save it.")
    print("  2. Open Power BI Desktop, Get Data, Text/CSV, and load the five")
    print("     files from that folder.")
    print("  3. Do NOT load Reviews.csv into Power BI. review_counts and")
    print("     review_activity already carry everything you need from it.")


if __name__ == "__main__":
    main()