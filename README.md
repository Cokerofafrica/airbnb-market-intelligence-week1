# Airbnb Market Intelligence, Listing Pricing and Guest Experience Analytics

AnalystLab Africa Experience Lab, Week 1
Track A, Data Analytics

Author: AYODEJI OLUWASEUN TEMITOPE
Submitted: 12-08-2026

---

## 1. What this project does

This project turns two supplied Airbnb files into an interactive Power BI dashboard that lets a stakeholder understand how listings are distributed across ten cities, what advertised prices look like inside each market, how hosts perform on the indicators available, and how review activity has changed over time.

The intended user is a market analyst or a prospective host who needs to understand an accommodation market before making a decision about it. The decisions it supports are which market to enter, what room and property format is standard in that market, what a typical asking price looks like there, and where service levels leave room to compete.

It deliberately does not estimate occupancy, bookings, revenue, profit or guest sentiment, because the supplied data cannot support any of those. See section 8.

---

## 2. Tools used

| Stage | Tool |
| --- | --- |
| Data loading and processing | DuckDB |
| Scripting and data quality | Python 3.12, pandas |
| Dashboard | Power BI Desktop |
| Version control | Git and GitHub |

Microsoft Excel was not used at any point, in line with section 8 of the assignment brief. The Reviews file holds 5,373,143 records, which is well beyond what a spreadsheet can hold, so DuckDB was used to aggregate it before anything reached Power BI.

---

## 3. Folder structure

```
analystlab-week1/
    data/
        raw/              the four supplied files, never modified
        processed/        the DuckDB database and the Power BI exports
    scripts/              the Python pipeline, numbered in run order
    docs/                 data quality, KPI definitions, validation, findings
    powerbi/              the .pbix file
    screenshots/          dashboard evidence
    README.md
```

---

## 4. How to reproduce this

Prerequisites: Python 3.12 and Power BI Desktop.

```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install duckdb pandas pyarrow tabulate
```

Place the four supplied files in `data/raw`, then run the scripts in order:

```
python scripts/01_load.py
python scripts/02_quality_checks.py
python scripts/03_export_for_powerbi.py
python scripts/04_validation_numbers.py
python scripts/06_insight_numbers.py
```

Each script prints what it is doing and writes its output to `docs`. Open `powerbi/airbnb_market_intelligence.pbix` and click Refresh to pick up the regenerated CSVs.

Note that `data/processed/powerbi/city_currency.csv` is maintained by hand and is not regenerated. Script 03 writes a blank template, which must then be completed with the currency code for each city.

**One warning.** Do not open `Reviews.csv` in Microsoft Excel, even to look at it. Excel silently truncates at 1,048,576 rows and will discard 4.3 million review records without any warning. If script 01 reports 1,048,575 reviews instead of 5,373,143, that is what has happened and the file must be replaced.

---

## 5. Data model

Five tables are loaded into Power BI.

| Table | Grain | Rows |
| --- | --- | --- |
| `listings_clean` | one row per listing | 279,712 |
| `review_counts` | one row per listing that has reviews | 193,556 |
| `review_activity` | one row per city, room type and month | aggregated |
| `dim_date` | one row per calendar day | generated |
| `city_currency` | one row per city | 10 |

Relationships:

- `city_currency[city]` one to many `listings_clean[city]`
- `city_currency[city]` one to many `review_activity[city]`
- `listings_clean[listing_id]` one to one `review_counts[listing_id]`
- `dim_date[date]` one to many `review_activity[review_month]`

`city_currency` acts as the shared city dimension filtering both fact tables. `dim_date` is marked as the date table.

The raw Reviews table is never loaded into Power BI. It is aggregated in DuckDB into `review_counts` and `review_activity` first, which keeps the report responsive and the file small while preserving every figure the dashboard needs. Both aggregates sum back to 5,373,143, which is checked in `docs/validation_evidence.md`.

---

## 6. Transformations applied, and why

| Transformation | Reason |
| --- | --- |
| `price_num` derived from `price` by stripping currency symbols and separators, then casting to a number | The price field could not be relied upon to arrive as numeric |
| `price_valid` flag added where `price_num > 0` | Lets price measures exclude invalid prices while listing counts still include every listing |
| Reviews aggregated to per listing and per city-month | 5.3 million rows cannot be loaded into a report tool directly |
| `dim_date` generated across the full review period | Required for correct time based analysis in Power BI |
| `city_currency` lookup created manually | The supplied data contains no currency field at all |
| `amenities` column removed on import | Long free text, not needed for the questions answered, and it inflates the file |
| Column data types set explicitly in Power Query | Power BI infers types from the first 1,000 rows, which are all Paris and are blank in several columns, causing numeric fields to be typed as text |

No rows were deleted from the listings table. 113 listings carry an invalid or non positive price and are excluded from price measures only, not from listing counts.

---

## 7. KPIs and why these ones

The full definition sheet is in `docs/kpi_definitions.md`. Eight of the ten questions in Track A Task 2 are answered, against a requirement of at least six.

The KPI set was derived rather than invented:

1. The four dashboard pages named in Task 3 dictated what had to be measured. Every measure traces back to a line in the brief.
2. Anything the data cannot support was rejected outright. There is no occupancy rate, revenue estimate or sentiment score anywhere in the set.
3. Price uses the median rather than the mean, because the price distribution is strongly right skewed and a mean would be dragged upward by a small number of extreme listings. `P95 Price (Local)` sits beside it to show the spread rather than hide it.
4. Every average that rests on an incomplete column is paired with a count of how many listings it is calculated from. Response rate covers 54 percent of listings and review scores 67 percent, and coverage varies by city.
5. `Total Listings` uses a distinct count of `listing_id` rather than a row count, so the figure stays correct even if a refresh ever duplicated rows.

---

## 8. Assumptions and limitations

**Currency.** The ten cities use eight different currencies and the supplied Listings table has no currency field. No conversion has been applied. Prices are analysed strictly within each city, in that city's own currency. Two measures enforce this: `Currency Context` names the currency in scope, and `Median Price (Guarded)` returns blank whenever more than one currency is selected, so a cross currency price figure cannot appear by accident.

**Advertised price is not revenue.** The data records asking prices. It establishes nothing about bookings, completed stays, occupancy or money received. No figure in this dashboard should be read as income.

**Review activity is not satisfaction.** Review count measures how much review activity a listing has accumulated. Older listings accumulate more reviews regardless of quality.

**No review text.** The Reviews file contains dates and identifiers only. Sentiment analysis and guest comment summarisation are not possible and have not been attempted.

**Missing data.** Host response rate is recorded for 53.96 percent of listings, host acceptance rate for 59.57 percent, bedrooms for 89.48 percent, and review scores for 67.32 percent. Blanks were left as blanks rather than imputed, because a missing response rate is not the same claim as a response rate of zero.

**The district field is unusable.** It is populated for 37,012 listings, which is exactly New York's listing count, so it exists for one city only. Neighbourhood, which is complete, was used instead.

**Unequal market sizes.** Paris accounts for 23.1 percent of all listings and Hong Kong for 2.5 percent. Any figure aggregated across all cities is weighted towards Paris, and city comparisons rest on very different sample sizes.

**Duplicate review identifiers.** The Reviews file contains repeated `review_id` values. These were investigated rather than deleted. See `docs/data_quality_assessment.md` section 3 for the finding and the treatment decision.

**Truncated source file.** The Reviews file initially supplied contained 1,048,575 records rather than 5,373,143. That figure is the Microsoft Excel worksheet row limit, indicating the file had been saved through a spreadsheet before distribution, and the surviving records covered Paris alone. A clean copy was obtained and all figures reported are calculated from the complete 5,373,143 records.

**The record ends in early 2021** and covers a period of severe disruption, with review activity falling 53.8 percent in 2020. These are historical figures and should not be read as describing the market today.

**Association is not causation.** Every relationship shown in this dashboard is an association between recorded fields. None of it demonstrates cause.

---

## 9. Validation

Three calculations were verified independently in SQL against the source data and compared with the dashboard. Total review records were counted three separate ways, from the raw reviews table and from both aggregate tables, and all three agree at 5,373,143. Filter response was checked on every page, including the currency guard returning blank when more than one currency is in scope.

Full evidence, including the figures and the matching results, is in `docs/validation_evidence.md`.

---

## 10. Privacy

Host and reviewer identifiers are used only to count and group. No host names, reviewer identities or contact details appear anywhere in the dashboard or in any exported file. The `reviewer_id` field is used solely to produce a distinct reviewer count and is not displayed.

---

## 11. Files

| File | What it is |
| --- | --- |
| `powerbi/airbnb_market_intelligence.pbix` | The dashboard |
| `scripts/01_load.py` | Loads both CSVs into DuckDB |
| `scripts/02_quality_checks.py` | Data inspection, writes the quality assessment |
| `scripts/03_export_for_powerbi.py` | Builds the clean tables and aggregates |
| `scripts/04_validation_numbers.py` | Independent figures for validation |
| `scripts/05_check_host_columns.py` | Column coverage check across all fields, and detail on the host and review score columns |
| `scripts/06_insight_numbers.py` | Figures behind the findings |
| `docs/data_quality_assessment.md` | Deliverable 3 |
| `docs/kpi_definitions.md` | Deliverable 4 |
| `docs/validation_evidence.md` | Deliverable 6 |
| `docs/executive_summary.md` | Deliverable 7 |
| `screenshots/` | Deliverable 5 |

The raw data files, the DuckDB database and the generated Power BI exports are excluded from this repository by `.gitignore`, because of their size. Running the scripts in section 4 regenerates all of them.

---

## 12. Attribution

Dataset: Airbnb Listings and Reviews, supplied by AnalystLab Africa as `Listings.csv`, `Reviews.csv` and two data dictionary files.

Tools: DuckDB, pandas, Power BI Desktop, Python, Git.

