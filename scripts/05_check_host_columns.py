
import os
import duckdb

DB_PATH = os.path.join("data", "processed", "airbnb.duckdb")

TARGETS = [
    "host_response_time",
    "host_response_rate",
    "host_acceptance_rate",
    "host_is_superhost",
    "host_since",
    "host_total_listings_count",
    "host_identity_verified",
    "review_scores_rating",
]

con = None


def df(sql):
    return con.sql(sql).df()


def main():
    global con

    if not os.path.exists(DB_PATH):
        print(f"No database at {DB_PATH}. Run scripts/01_load.py first.")
        return

    con = duckdb.connect(DB_PATH, read_only=True)

    cols = list(df("DESCRIBE listings_clean")["column_name"])
    total = int(df("SELECT count(*) FROM listings_clean").iloc[0, 0])
    print(f"listings_clean has {total:,} rows\n")

    print("=" * 68)
    print("ALL COLUMNS AND HOW MANY VALUES THEY ACTUALLY HOLD")
    print("=" * 68)
    for c in cols:
        filled = int(
            df(f'SELECT count("{c}") FROM listings_clean').iloc[0, 0]
        )
        pct = filled / total * 100
        flag = "  <-- EMPTY" if filled == 0 else ""
        print(f"  {c:32s} {filled:>9,} filled  {pct:6.2f}%{flag}")

    print()
    print("=" * 68)
    print("DETAIL ON THE HOST AND SCORE COLUMNS")
    print("=" * 68)

    for c in TARGETS:
        if c not in cols:
            print(f"\n{c}: this column does not exist in the table")
            continue

        info = df(
            f"""
            SELECT count(*) AS rows,
                   count("{c}") AS filled,
                   count(DISTINCT "{c}") AS distinct_values
            FROM listings_clean
            """
        )
        filled = int(info["filled"].iloc[0])
        distinct = int(info["distinct_values"].iloc[0])

        print(f"\n{c}")
        print(f"  filled: {filled:,} of {total:,}   distinct values: {distinct}")

        if filled == 0:
            print("  COMPLETELY EMPTY. No chart is possible from this column.")
            continue

        sample = df(
            f"""
            SELECT "{c}" AS value, count(*) AS rows
            FROM listings_clean
            WHERE "{c}" IS NOT NULL
            GROUP BY 1 ORDER BY 2 DESC LIMIT 8
            """
        )
        print("  most common values:")
        for _, r in sample.iterrows():
            print(f"    {str(r['value'])[:40]:42s} {int(r['rows']):>9,}")

        if c in ("host_response_rate", "host_acceptance_rate", "review_scores_rating"):
            coverage = df(
                f"""
                SELECT city,
                       count(*) AS listings,
                       count("{c}") AS with_value
                FROM listings_clean
                GROUP BY city ORDER BY with_value DESC
                """
            )
            print("  coverage by city:")
            for _, r in coverage.iterrows():
                print(f"    {r['city'][:20]:22s} "
                      f"{int(r['with_value']):>8,} of {int(r['listings']):>8,}")

    con.close()


if __name__ == "__main__":
    main()