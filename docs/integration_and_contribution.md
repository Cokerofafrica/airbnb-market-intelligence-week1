# Integration, Collaboration and Individual Contribution
 
Airbnb Market Intelligence project, Week 1, Data Analytics track.
 
Section 7 of the brief requires shared definitions across the five tracks and evidence of how this track's work supports the overall project. Section 9 requires evidence of individual contribution and a record of meaningful improvements.
 
---
 
## 1. Shared definitions used in this track
 
The brief requires consistent definitions for eight concepts. These are
the definitions this dashboard applies.
 
| Concept | Definition applied here | How it is calculated |
| --- | --- | --- |
| Listing count | The number of distinct listing records in Listings.csv | `DISTINCTCOUNT(listing_id)`, not a row count, so the figure survives any accidental duplication |
| Advertised price | The asking price recorded in the `price` field, parsed to a number and in the listing's own local currency. Not revenue, not a booked rate | `price_num`, derived by stripping separators and casting. Listings with a value of zero or below are excluded from price measures through the `price_valid` flag |
| Room type | The host-declared `room_type` field. Four values: Entire place, Private room, Hotel room, Shared room | Used as supplied, no regrouping |
| Property type | The host-declared `property_type` field. A long-tailed field with many rare categories | Used as supplied. Charts apply a Top 10 filter by listing count so rare categories do not create noise |
| Host performance indicators | `host_response_rate`, `host_acceptance_rate` and `host_is_superhost` | Rates averaged over recorded values only. The count of listings behind each average is displayed beside it |
| Review count | The number of review records associated with a listing in Reviews.csv | `SUM(review_counts[review_count])`, aggregated in DuckDB before reaching Power BI |
| Review activity | Review records grouped by city, room type and month. A measure of accumulated activity over a listing's lifetime, not of bookings or satisfaction | `SUM(review_activity[reviews])` against the date table |
| Listing-level review rating | The `review_scores_rating` field in Listings.csv, on a 0 to 100 scale. Present for 188,307 of 279,712 listings | `AVERAGE(review_scores_rating)`, with `Listings with a Review Score` shown alongside |
 
---
 
## 2. What this track contributes to the wider project
 
The brief states plainly that integration must not be claimed where it
has not occurred. The following is an honest account.
 
**What this track produced that other tracks can consume:**
 
- Validated listing and review totals: 279,712 listings, 5,373,143 review records, 182,024 hosts, 193,556 listings with at least one review, 188,307 with a review score. Every one reconciled three ways where possible and documented in `validation_evidence.md`. Any track reporting a different total has a problem to explain.
- A cleaned, typed dataset and two review aggregates, reproducible from the raw files by running the numbered scripts.
- A city to currency mapping, built by hand because the source contains no currency field. Tracks B and C both face the same currency problem and can use this mapping directly.
- Four data-quality findings that affect every track equally: the truncated Reviews file, the `district` field being populated for New York only the 113 invalid prices, and numeric columns being inferred as text because the first 1,000 rows are all Paris and largely blank.
- The eight shared definitions in section 1 above.
 
**What this track consumed from other tracks:**
 
Nothing. This work was produced independently from the supplied files. No output from the Data Science, Machine Learning, Generative AI or Project Management tracks was used in producing this dashboard, and no integration with those outputs is claimed.
 
**Where integration would naturally occur in a later iteration:**
 
- The Machine Learning track's price prediction could be surfaced as a page in this dashboard, alongside the actual advertised price, using
  the same currency handling.
- The Generative AI assistant should answer numerical questions from the same validated aggregates used here rather than calculating its own, so that the two never disagree.

---
 
## 3. Individual contribution
 
All work in this repository was produced individually: the DuckDB pipeline, the five analysis scripts, the Power BI data model, the seventeen DAX measures, the four dashboard pages, the validation testing and all documentation.
 
---
 
## 4. Record of meaningful improvements made during the week
 
The brief asks for a record of improvements made after feedback. These are the substantive corrections made to the work in progress, each of
which changed the output.
 
| Improvement | What prompted it | What changed |
| --- | --- | --- |
| Replaced the supplied Reviews.csv | A validation check showed 1,048,575 review records against the 5,373,143 stated in the brief. That figure is the Excel worksheet row limit | Review analysis had covered Paris only and reported zero for the other nine cities. After replacement, all ten cities carry real figures and Finding 6 became possible |
| Set column data types explicitly in Power Query | Several measures failed with type errors. Power BI had inferred `price_num`, `host_response_rate`, `host_acceptance_rate` and `review_scores_rating` as text, because it samples the first 1,000 rows and those are all Paris rows with blanks | Host and price measures calculate correctly. The price slicer became a range control rather than a value list |
| Added the currency guard measures | With no city selected the pricing page was displaying a pooled median of 150, which is an average of baht, euros, pesos and rand | `Median Price (Guarded)` now returns blank whenever more than one currency is in scope, and `Currency Context` names the currency being shown |
| Completed the city to currency mapping | The guard was not firing because the currency codes had been left blank, so the distinct count of currencies was zero rather than eight | The guard now works, and the per-city table displays the currency alongside each price |
| Applied Top N filters to the property type charts | The review score by property type chart was ranking obscure categories such as "Shared room in island", each holding a handful of listings scoring near 100 | Charts now show the ten property types that actually represent the market |
| Replaced `district` with `neighbourhood` | A coverage check showed `district` populated for 37,012 rows, exactly New York's listing count | Neighbourhood concentration could then be analysed across all ten cities, which produced Finding 4 |
| Added the `Listings with Reviews` measure | Validation row 9 had no dashboard equivalent to check against | The gap between 193,556 listings with reviews and 188,307 with a score became visible on the page rather than buried in a document |
 