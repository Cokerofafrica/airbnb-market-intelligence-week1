# KPI Definition Sheet
 
Airbnb Market Intelligence project, Week 1, Data Analytics track.
 
Eight of the ten questions in Track A Task 2 are answered. The brief asks
for at least six.
 
Every price measure is reported in the local currency of the city being
viewed. No price figure in this dashboard mixes currencies. See the
currency rule at the end of this document.
 
---
 
## Page 1: Airbnb Market Overview
 
### Q1. Which cities have the highest number of listings?
 
| | |
| --- | --- |
| KPI | Total Listings |
| Calculation | `DISTINCTCOUNT(listings_clean[listing_id])`, split by city |
| Visual | Bar chart, city on the axis, Total Listings as the value, sorted descending |
| Business interpretation | Shows where supply is concentrated. A high listing count means a crowded market where a new host competes with many similar properties. A low count may mean either low demand or an underserved market, and this data cannot tell the two apart. |
| Limitation | Listing counts are an extract, not a live census of each city. |
 
### Q2. How are listings distributed across room types?
 
| | |
| --- | --- |
| KPI | Share of Listings by Room Type |
| Calculation | `DIVIDE([Total Listings], CALCULATE([Total Listings], ALL(listings_clean[room_type])))` |
| Visual | Bar chart or donut, room_type on the axis |
| Business interpretation | Tells a stakeholder what kind of accommodation the market actually offers. A market dominated by entire homes serves a different traveller than one dominated by private rooms. |
| Limitation | Room type is self reported by the host at listing time. |
 
### Q3. Which property types are most common?
 
| | |
| --- | --- |
| KPI | Total Listings by Property Type |
| Calculation | `DISTINCTCOUNT(listings_clean[listing_id])`, split by property_type, top 10 only |
| Visual | Horizontal bar chart with a Top N filter of 10 |
| Business interpretation | Identifies the standard property format in each market, which is the baseline a new listing is compared against. |
| Limitation | The property_type field has a long tail of rare categories, so only the top 10 are shown. |
 
---
 
## Page 2: Pricing and Property Analysis
 
### Q4. How do advertised prices vary across cities, within each local currency?
 
| | |
| --- | --- |
| KPI | Median Advertised Price (Local Currency) |
| Calculation | `CALCULATE(MEDIAN(listings_clean[price_num]), listings_clean[price_num] > 0)` |
| Visual | Table with columns city, currency_code, median price, 95th percentile, listing count. A table, not a bar chart, because bars invite a cross currency comparison that the data does not support. |
| Business interpretation | Gives the typical asking price inside each market. The median is used rather than the mean because the price distribution is strongly right skewed, so a mean would be pulled upward by a small number of very expensive listings. |
| Limitation | Prices are in different currencies across cities and cannot be ranked against each other. Advertised price is an asking price, not realised revenue. |
 
### Q4b. How does price vary by room type and capacity within one city?
 
| | |
| --- | --- |
| KPI | Median Advertised Price (Local Currency), filtered to a single city |
| Calculation | Same measure, with the city slicer set to one city, split by room_type and by accommodates |
| Visual | Bar chart by room_type, and a line or column chart by accommodates |
| Business interpretation | Shows what a host can expect to ask as capacity or privacy increases, which supports pricing decisions for a specific property. |
| Limitation | Association only. Larger capacity is not shown to cause a higher price. |
 
---
 
## Page 3: Host Performance Analysis
 
### Q5. How do host response and acceptance indicators vary across cities?
 
| | |
| --- | --- |
| KPI | Average Host Response Rate, Average Host Acceptance Rate |
| Calculation | `AVERAGE(listings_clean[host_response_rate])` and `AVERAGE(listings_clean[host_acceptance_rate])` |
| Visual | Clustered bar chart by city |
| Business interpretation | Response and acceptance indicators are the only service quality signals in the supplied data. Markets with low averages suggest a service gap a responsive host could compete on. |
| Limitation | Both fields have substantial missing values, so each city average rests on a different number of listings. Show the non blank count beside the average. |
 
### Q6. How many listings does each host operate?
 
| | |
| --- | --- |
| KPI | Listings per Host |
| Calculation | `DIVIDE([Total Listings], DISTINCTCOUNT(listings_clean[host_id]))` |
| Visual | Card for the overall figure, plus a bar chart of the top 10 hosts by listing count |
| Business interpretation | Separates single property hosts from multi listing operators. A market with many multi listing hosts behaves more like a commercial rental sector than a peer to peer one. |
| Limitation | host_id is used only to count and group. No host identifying detail is displayed, in line with the privacy requirement in section 7 of the brief. |
 
---
 
## Page 4: Review Activity and Listing Scores
 
### Q7. How many reviews are recorded for each listing?
 
| | |
| --- | --- |
| KPI | Total Review Records, Reviews per Listing |
| Calculation | `SUM(review_counts[review_count])` and `DIVIDE([Total Review Records], [Total Listings])` |
| Visual | Card for the total, histogram of review_count, table of the top 20 listings by review volume |
| Business interpretation | Review volume indicates how much booking activity a listing has accumulated over its lifetime. It is a proxy for exposure, not for guest satisfaction. |
| Limitation | Review count measures activity, not satisfaction, and not occupancy. Older listings accumulate more reviews regardless of quality. |
 
### Q8. How does review activity change over time?
 
| | |
| --- | --- |
| KPI | Reviews per Month |
| Calculation | `SUM(review_activity[reviews])` plotted against `dim_date[month_start]` |
| Visual | Line chart, with a city slicer |
| Business interpretation | Reveals seasonality and long term growth or decline in platform activity per market, which supports timing decisions. |
| Limitation | A review is written after a stay, so the review date lags the stay date by an unknown interval. |
 
### Q9. How do listing level review scores differ across property types?
 
| | |
| --- | --- |
| KPI | Average Review Score Rating |
| Calculation | `AVERAGE(listings_clean[review_scores_rating])` |
| Visual | Bar chart by property_type with a Top N filter, and a scatter of review_count against review_scores_rating |
| Business interpretation | Shows whether certain property formats are rated more favourably. The scatter shows whether heavily reviewed listings also hold high ratings. |
| Limitation | Review scores are missing for every listing with no reviews, so this measure covers a subset of listings. Any pattern in the scatter is an association, not a cause. |
 
---
 
## The currency rule applied in this dashboard
 
The supplied Listings table has no currency field and the ten cities use
eight different currencies. The approach taken here is to analyse prices
within each city, in that city's own currency, and to perform no currency
conversion.
 
Three controls enforce this:
 
1. Every price visual sits on a page with a single select city slicer.
2. A measure called `Currency Context` prints the currency code of the
   selected city, or the words "mixed currencies" when more than one
   currency is in scope.
3. A measure called `Median Price (Guarded)` returns blank whenever more
   than one currency is in scope, so a cross currency price figure cannot
   appear on the canvas by accident.
 
---
 
## DAX measures to create
 
Create these on the `listings_clean` table. Names must match exactly,
because the later measures reference the earlier ones.
 
```
Total Listings = DISTINCTCOUNT(listings_clean[listing_id])
```
 
```
Cities Represented = DISTINCTCOUNT(city_currency[city])
```
 
```
Distinct Hosts = DISTINCTCOUNT(listings_clean[host_id])
```
 
```
Listings per Host = DIVIDE([Total Listings], [Distinct Hosts])
```
 
```
Listings with Valid Price =
CALCULATE(COUNTROWS(listings_clean), listings_clean[price_num] > 0)
```
 
```
Median Price (Local) =
CALCULATE(MEDIAN(listings_clean[price_num]), listings_clean[price_num] > 0)
```
 
```
P95 Price (Local) =
CALCULATE(
    PERCENTILE.INC(listings_clean[price_num], 0.95),
    listings_clean[price_num] > 0
)
```
 
```
Currency Context =
IF(
    DISTINCTCOUNT(city_currency[currency_code]) = 1,
    SELECTEDVALUE(city_currency[currency_code]),
    "mixed currencies"
)
```
 
```
Median Price (Guarded) =
IF(
    DISTINCTCOUNT(city_currency[currency_code]) > 1,
    BLANK(),
    [Median Price (Local)]
)
```
 
```
Total Review Records = SUM(review_counts[review_count])
```
 
```
Reviews per Listing = DIVIDE([Total Review Records], [Total Listings])
```
 
```
Reviews in Period = SUM(review_activity[reviews])
```
 
```
Avg Review Score = AVERAGE(listings_clean[review_scores_rating])
```
 
```
Listings with a Review Score =
CALCULATE(
    COUNTROWS(listings_clean),
    NOT ISBLANK(listings_clean[review_scores_rating])
)
```
 
```
Avg Host Response Rate = AVERAGE(listings_clean[host_response_rate])
```
 
```
Avg Host Acceptance Rate = AVERAGE(listings_clean[host_acceptance_rate])
```
 
```
Listings with Response Rate =
CALCULATE(
    COUNTROWS(listings_clean),
    NOT ISBLANK(listings_clean[host_response_rate])
)
```
 