# Data Quality Assessment
 
Airbnb Market Intelligence project, Week 1, Data Analytics track.
Generated from `data\processed\airbnb.duckdb` by `scripts/02_quality_checks.py`.
 
## 1. Dataset shape
 
| table    |      rows |   columns |
|:---------|----------:|----------:|
| listings |   279,712 |        33 |
| reviews  | 5,373,143 |         4 |
 
## 2. Primary key check on listings
 
|   total_rows |   distinct_listing_ids |   difference |
|-------------:|-----------------------:|-------------:|
|       279712 |                 279712 |            0 |
 
listing_id is unique, so it is a valid primary key.
 
## 3. Duplicate review identifiers
Number of review_id values that appear more than once: 160
Total rows involved: 320
 
First 20 of them:
 
|   review_id |   times_repeated |
|------------:|-----------------:|
|   200088015 |                2 |
|   205182329 |                2 |
|   223954194 |                2 |
|   256197483 |                2 |
|   256940062 |                2 |
|   267670224 |                2 |
|   268584240 |                2 |
|   273473836 |                2 |
|   275984980 |                2 |
|   280843268 |                2 |
|   289753825 |                2 |
|   294423663 |                2 |
|   303293968 |                2 |
|   307840556 |                2 |
|   327085784 |                2 |
|   329562820 |                2 |
|   330884408 |                2 |
|   331068452 |                2 |
|   332797584 |                2 |
|   335456934 |                2 |
 
Are the repeats on the same listing or on different listings?
 
| pattern                            |   duplicated_review_ids |   rows_affected |
|:-----------------------------------|------------------------:|----------------:|
| repeated across different listings |                     160 |             320 |
 
If they sit on different listings, review_id is not a global
identifier in this extract, so use listing_id + review_id as the
key and keep the rows. Record that choice in section 11.
 
## 4. Composite key check on reviews
 
|   total_rows |   distinct_pairs |   difference |
|-------------:|-----------------:|-------------:|
|      5373143 |          5373143 |            0 |
 
If difference is 0, listing_id + review_id together form a unique key.
 
## 5. Listing to review relationship
Review rows with no matching listing (orphans): 0
Listings with no review record at all: 86,156 (30.8% of listings)
 
The relationship is one to many: one listing, many review rows.
Listings with no reviews must still appear in listing counts, so use
a left join from listings to reviews, never an inner join.
 
## 6. Missing values in listings
 
| column                      |   missing | percent   |
|:----------------------------|----------:|:----------|
| district                    |   242,700 | 86.77%    |
| host_response_time          |   128,782 | 46.04%    |
| host_response_rate          |   128,782 | 46.04%    |
| host_acceptance_rate        |   113,087 | 40.43%    |
| review_scores_value         |    91,785 | 32.81%    |
| review_scores_location      |    91,775 | 32.81%    |
| review_scores_checkin       |    91,771 | 32.81%    |
| review_scores_accuracy      |    91,713 | 32.79%    |
| review_scores_communication |    91,687 | 32.78%    |
| review_scores_cleanliness   |    91,665 | 32.77%    |
| review_scores_rating        |    91,405 | 32.68%    |
| bedrooms                    |    29,435 | 10.52%    |
| host_location               |       840 | 0.30%     |
| name                        |       175 | 0.06%     |
| host_since                  |       165 | 0.06%     |
| host_identity_verified      |       165 | 0.06%     |
| host_has_profile_pic        |       165 | 0.06%     |
| host_total_listings_count   |       165 | 0.06%     |
| host_is_superhost           |       165 | 0.06%     |
 
 
## 7. Column types in listings
 
| column_name                 | column_type   |
|:----------------------------|:--------------|
| listing_id                  | BIGINT        |
| name                        | VARCHAR       |
| host_id                     | BIGINT        |
| host_since                  | VARCHAR       |
| host_location               | VARCHAR       |
| host_response_time          | VARCHAR       |
| host_response_rate          | DOUBLE        |
| host_acceptance_rate        | DOUBLE        |
| host_is_superhost           | VARCHAR       |
| host_total_listings_count   | DOUBLE        |
| host_has_profile_pic        | VARCHAR       |
| host_identity_verified      | VARCHAR       |
| neighbourhood               | VARCHAR       |
| district                    | VARCHAR       |
| city                        | VARCHAR       |
| latitude                    | DOUBLE        |
| longitude                   | DOUBLE        |
| property_type               | VARCHAR       |
| room_type                   | VARCHAR       |
| accommodates                | BIGINT        |
| bedrooms                    | DOUBLE        |
| amenities                   | VARCHAR       |
| price                       | BIGINT        |
| minimum_nights              | BIGINT        |
| maximum_nights              | BIGINT        |
| review_scores_rating        | DOUBLE        |
| review_scores_accuracy      | DOUBLE        |
| review_scores_cleanliness   | DOUBLE        |
| review_scores_checkin       | DOUBLE        |
| review_scores_communication | DOUBLE        |
| review_scores_location      | DOUBLE        |
| review_scores_value         | DOUBLE        |
| instant_bookable            | VARCHAR       |
 
## 8. Cities present
 
| city           |   listings |
|:---------------|-----------:|
| Paris          |     64,690 |
| New York       |     37,012 |
| Sydney         |     33,630 |
| Rome           |     27,647 |
| Rio de Janeiro |     26,615 |
| Istanbul       |     24,519 |
| Mexico City    |     20,065 |
| Bangkok        |     19,361 |
| Cape Town      |     19,086 |
| Hong Kong      |      7,087 |
 
There is no currency column in the supplied data, so prices in
different cities are in different currencies and must not be
compared directly. Script 03 writes a city to currency mapping
for you to fill in.
 
## 9. Advertised prices
 
|   rows |   parsed_ok |   could_not_parse |   zero_or_negative |   minimum |   maximum |
|-------:|------------:|------------------:|-------------------:|----------:|----------:|
| 279712 |      279712 |                 0 |                113 |         0 |    625216 |
 
Price distribution by city, each in its own local currency:
 
| city           |   listings |   invalid_prices |   median_price |   p95_price |   max_price |
|:---------------|-----------:|-----------------:|---------------:|------------:|------------:|
| Paris          |      64690 |               62 |             80 |       270   |       12000 |
| New York       |      37012 |               28 |             99 |       349   |       10000 |
| Sydney         |      33630 |                0 |            120 |       700   |       28613 |
| Rome           |      27647 |                6 |             65 |       239.7 |       10571 |
| Rio de Janeiro |      26615 |                7 |            280 |      1957   |      625216 |
| Istanbul       |      24519 |                2 |            252 |      1185   |      179532 |
| Mexico City    |      20065 |                7 |            661 |      2861   |      499000 |
| Bangkok        |      19361 |                1 |           1100 |      5286   |      300177 |
| Cape Town      |      19086 |                0 |           1069 |      7867.5 |      180000 |
| Hong Kong      |       7087 |                0 |            386 |      1938   |       83665 |
 
The gap between the 95th percentile and the maximum shows how
far the extreme values stretch. Use the median, not the mean,
for price, and say so in your README.
 
## 10. Review activity date range
 
| first_review        | last_review         |   listings_with_reviews |
|:--------------------|:--------------------|------------------------:|
| 2008-11-16 00:00:00 | 2021-03-01 00:00:00 |                  193556 |
 
## 11. Cleaning and transformation decisions
 
Every issue identified in sections 1 to 10 above, with the treatment
applied and the reason for it.
 
| Issue found | Decision taken | Reason | Effect on analysis |
| --- | --- | --- | --- |
| Supplied Reviews.csv held 1,048,575 records instead of 5,373,143 | Identified as Excel row-limit truncation and obtained a clean copy | 1,048,576 is the maximum row count of an Excel worksheet, and the surviving records covered Paris only | Review analysis would have been limited to one city and silently wrong for the other nine |
| Duplicated review_id values | Investigated and retained. listing_id plus review_id used as the key rather than review_id alone | The combination is unique across the supplied records, so no genuine duplicate rows exist | Total review records remain complete at 5,373,143 |
| Missing district information, 13.23% filled | Column excluded. neighbourhood used instead | 37,012 populated rows is exactly New York's listing count, so the field exists for one city only | Neighbourhood analysis covers all ten cities rather than one |
| Missing bedrooms, 89.48% filled | Left blank, not imputed | An unrecorded bedroom count is not evidence of zero bedrooms | Bedrooms not used as a primary KPI. Accommodation capacity, which is complete, used instead |
| Missing review scores, 67.32% filled | Left blank, not imputed | Listings with no reviews have no score to record | Score measures report on scored listings only, and Listings with a Review Score is shown beside every average |
| Missing host response and acceptance indicators, 53.96% and 59.57% filled | Left blank, not imputed | A missing response rate is not the same claim as a response rate of zero | Averages are calculated on recorded values only, and coverage varies from 36.1% in Paris to 83.8% in Hong Kong |
| Zero or non-positive prices, 113 listings | Flagged with price_valid and excluded from price measures only | A price of zero cannot be a genuine advertised rate | Listing counts still include all 279,712 listings. Price measures cover 279,599 |
| Extreme high advertised prices | No rows removed. Median used instead of mean, with the 95th percentile reported alongside | Removing them would discard real listings. The median is not distorted by them | Price figures describe the typical listing rather than being dragged by outliers |
| No currency column in the source data | A city-to-currency lookup table was created manually. No conversion applied | The ten cities use eight currencies and no field records which | Prices are analysed within each city only. Currency Context names the currency in scope and Median Price (Guarded) returns blank whenever more than one currency is selected |
| Numeric columns imported as text | Data types set explicitly in Power Query | Power BI infers types from the first 1,000 rows, which are all Paris and blank in several columns | Measures using AVERAGE and numeric comparison now calculate correctly |
 
## 12. Limitations of the supplied data
 
- Prices are in local currencies with no currency field, so raw
  amounts cannot be compared across cities.
- The Reviews file holds dates and identifiers only, with no written
  comments, so sentiment analysis is not possible.
- Nothing in the data establishes bookings, occupancy or revenue.
  Advertised price is an asking price, not money earned.
- Review count measures review activity, not guest satisfaction.
- Listing counts differ a lot between cities, so city comparisons
  rest on unequal sample sizes.
- Any relationship found here is an association, not a cause.
 