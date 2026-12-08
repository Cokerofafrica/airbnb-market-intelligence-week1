
import os
import duckdb
import pandas as pd

DB_PATH = os.path.join("data", "processed", "airbnb.duckdb")
OUT_PATH = os.path.join("docs", "data_quality_assessment.md")

report = []
con = None


def say(text=""):
    """Print to screen and keep it for the report file."""
    print(text)
    report.append(text)


def df(sql):
    """Run a query and return a dataframe. Always drains the result fully,
    which stops DuckDB complaining about an unfinished result."""
    return con.sql(sql).df()


def scalar(sql):
    """Run a query that returns a single value."""
    return df(sql).iloc[0, 0]


def table(frame, limit=None):
    if limit:
        frame = frame.head(limit)
    say()
    say(frame.to_markdown(index=False))
    say()


def main():
    global con

    if not os.path.exists(DB_PATH):
        print(f"No database at {DB_PATH}. Run scripts/01_load.py first.")
        return

    os.makedirs("docs", exist_ok=True)
    con = duckdb.connect(DB_PATH, read_only=True)

    listing_cols = list(df("DESCRIBE listings")["column_name"])

    def has(col):
        return col in listing_cols

    say("# Data Quality Assessment")
    say()
    say("Airbnb Market Intelligence project, Week 1, Data Analytics track.")
    say(f"Generated from `{DB_PATH}` by `scripts/02_quality_checks.py`.")
    say()

    # ---------------------------------------------------------------- shape
    say("## 1. Dataset shape")
    rows = []
    for t in ("listings", "reviews"):
        n = int(scalar(f"SELECT count(*) FROM {t}"))
        c = len(df(f"DESCRIBE {t}"))
        rows.append({"table": t, "rows": f"{n:,}", "columns": c})
    table(pd.DataFrame(rows))

    # ------------------------------------------------------------- the keys
    say("## 2. Primary key check on listings")
    pk = df(
        """
        SELECT count(*) AS total_rows,
               count(DISTINCT listing_id) AS distinct_listing_ids,
               count(*) - count(DISTINCT listing_id) AS difference
        FROM listings
        """
    )
    table(pk)
    if int(pk["difference"].iloc[0]) == 0:
        say("listing_id is unique, so it is a valid primary key.")
    else:
        say("listing_id repeats. Investigate before treating it as a primary key.")
    say()

    say("## 3. Duplicate review identifiers")
    dupes = df(
        """
        SELECT review_id, count(*) AS times_repeated
        FROM reviews
        GROUP BY review_id
        HAVING count(*) > 1
        ORDER BY times_repeated DESC, review_id
        """
    )
    say(f"Number of review_id values that appear more than once: {len(dupes):,}")
    if len(dupes):
        say(f"Total rows involved: {int(dupes['times_repeated'].sum()):,}")
        say()
        say("First 20 of them:")
        table(dupes, limit=20)

        say("Are the repeats on the same listing or on different listings?")
        spread = df(
            """
            WITH d AS (
                SELECT review_id
                FROM reviews
                GROUP BY review_id
                HAVING count(*) > 1
            ),
            per_id AS (
                SELECT r.review_id,
                       count(DISTINCT r.listing_id) AS listings_involved,
                       count(*) AS rows_for_this_id
                FROM reviews r
                JOIN d ON r.review_id = d.review_id
                GROUP BY r.review_id
            )
            SELECT CASE WHEN listings_involved = 1
                        THEN 'repeated on the same listing'
                        ELSE 'repeated across different listings' END AS pattern,
                   count(*) AS duplicated_review_ids,
                   sum(rows_for_this_id) AS rows_affected
            FROM per_id
            GROUP BY 1
            ORDER BY 2 DESC
            """
        )
        table(spread)
        say("If they sit on different listings, review_id is not a global")
        say("identifier in this extract, so use listing_id + review_id as the")
        say("key and keep the rows. Record that choice in section 11.")
    else:
        say("No duplicated review_id values found in this copy of the file.")
    say()

    say("## 4. Composite key check on reviews")
    comp = df(
        """
        SELECT count(*) AS total_rows,
               count(DISTINCT (listing_id, review_id)) AS distinct_pairs,
               count(*) - count(DISTINCT (listing_id, review_id)) AS difference
        FROM reviews
        """
    )
    table(comp)
    say("If difference is 0, listing_id + review_id together form a unique key.")
    say()

    # ------------------------------------------------------- relationship
    say("## 5. Listing to review relationship")
    orphans = int(
        scalar(
            """
            SELECT count(*) FROM reviews r
            LEFT JOIN listings l ON r.listing_id = l.listing_id
            WHERE l.listing_id IS NULL
            """
        )
    )
    no_reviews = int(
        scalar(
            """
            SELECT count(*) FROM listings l
            LEFT JOIN (SELECT DISTINCT listing_id FROM reviews) r
                   ON l.listing_id = r.listing_id
            WHERE r.listing_id IS NULL
            """
        )
    )
    total_listings = int(scalar("SELECT count(*) FROM listings"))

    say(f"Review rows with no matching listing (orphans): {orphans:,}")
    say(f"Listings with no review record at all: {no_reviews:,} "
        f"({no_reviews / total_listings * 100:.1f}% of listings)")
    say()
    say("The relationship is one to many: one listing, many review rows.")
    say("Listings with no reviews must still appear in listing counts, so use")
    say("a left join from listings to reviews, never an inner join.")
    say()

    # ----------------------------------------------------- missing values
    say("## 6. Missing values in listings")
    frame = df("SELECT * FROM listings")
    miss = frame.isna().sum()
    miss = miss[miss > 0].sort_values(ascending=False)
    if len(miss) == 0:
        say("No missing values found.")
    else:
        md = pd.DataFrame({
            "column": miss.index,
            "missing": [f"{v:,}" for v in miss.values],
            "percent": [f"{v / len(frame) * 100:.2f}%" for v in miss.values],
        })
        table(md)
    say()

    say("## 7. Column types in listings")
    table(df("DESCRIBE listings")[["column_name", "column_type"]])

    # ------------------------------------------------------------ cities
    say("## 8. Cities present")
    if has("city"):
        cities = df(
            """
            SELECT city, count(*) AS listings
            FROM listings GROUP BY city ORDER BY listings DESC
            """
        )
        cities["listings"] = cities["listings"].map("{:,}".format)
        table(cities)
        say("There is no currency column in the supplied data, so prices in")
        say("different cities are in different currencies and must not be")
        say("compared directly. Script 03 writes a city to currency mapping")
        say("for you to fill in.")
    else:
        say("No column named 'city' found. Check the data dictionary.")
    say()

    # ------------------------------------------------------------- prices
    say("## 9. Advertised prices")
    if has("price"):
        price_overall = df(
            """
            WITH p AS (
                SELECT TRY_CAST(
                    REPLACE(REPLACE(CAST(price AS VARCHAR), '$', ''), ',', '')
                    AS DOUBLE) AS price_num
                FROM listings
            )
            SELECT count(*) AS rows,
                   count(price_num) AS parsed_ok,
                   count(*) FILTER (WHERE price_num IS NULL) AS could_not_parse,
                   count(*) FILTER (WHERE price_num <= 0) AS zero_or_negative,
                   min(price_num) AS minimum,
                   max(price_num) AS maximum
            FROM p
            """
        )
        table(price_overall)

        if has("city"):
            say("Price distribution by city, each in its own local currency:")
            by_city = df(
                """
                WITH p AS (
                    SELECT city,
                           TRY_CAST(
                             REPLACE(REPLACE(CAST(price AS VARCHAR), '$', ''), ',', '')
                             AS DOUBLE) AS price_num
                    FROM listings
                )
                SELECT city,
                       count(*) AS listings,
                       count(*) FILTER (WHERE price_num IS NULL OR price_num <= 0)
                         AS invalid_prices,
                       round(median(price_num), 2) AS median_price,
                       round(quantile_cont(price_num, 0.95), 2) AS p95_price,
                       round(max(price_num), 2) AS max_price
                FROM p GROUP BY city ORDER BY listings DESC
                """
            )
            table(by_city)
            say("The gap between the 95th percentile and the maximum shows how")
            say("far the extreme values stretch. Use the median, not the mean,")
            say("for price, and say so in your README.")
    else:
        say("No column named 'price' found. Check the data dictionary.")
    say()

    # ------------------------------------------------------ review dates
    say("## 10. Review activity date range")
    try:
        table(
            df(
                """
                SELECT min(date) AS first_review,
                       max(date) AS last_review,
                       count(DISTINCT listing_id) AS listings_with_reviews
                FROM reviews
                """
            )
        )
    except Exception as err:
        say(f"Could not read the date range: {err}")
        say()

    # ------------------------------------------------- decisions to write
    say("## 11. Cleaning and transformation decisions")
    say()
    say("Fill this in yourself. The assignment scores the reasoning, not just")
    say("the numbers above. One row per decision.")
    say()
    say("| Issue found | Decision taken | Reason | Effect on analysis |")
    say("| --- | --- | --- | --- |")
    say("| Duplicated review_id values | | | |")
    say("| Missing district information | | | |")
    say("| Missing bedrooms | | | |")
    say("| Missing review scores | | | |")
    say("| Missing host response and acceptance indicators | | | |")
    say("| Zero or non positive prices | | | |")
    say("| Extreme high prices | | | |")
    say("| No currency column in the source data | | | |")
    say()

    say("## 12. Limitations of the supplied data")
    say()
    say("- Prices are in local currencies with no currency field, so raw")
    say("  amounts cannot be compared across cities.")
    say("- The Reviews file holds dates and identifiers only, with no written")
    say("  comments, so sentiment analysis is not possible.")
    say("- Nothing in the data establishes bookings, occupancy or revenue.")
    say("  Advertised price is an asking price, not money earned.")
    say("- Review count measures review activity, not guest satisfaction.")
    say("- Listing counts differ a lot between cities, so city comparisons")
    say("  rest on unequal sample sizes.")
    say("- Any relationship found here is an association, not a cause.")
    say()

    con.close()

    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write("\n".join(report))

    print(f"\nReport written to {OUT_PATH}")


if __name__ == "__main__":
    main()
