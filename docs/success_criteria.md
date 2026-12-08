# Success Criteria
 
Airbnb Market Intelligence project, Week 1, Data Analytics track.
 
Common Requirements, Task 3 of the assignment brief asks for at least three measurable criteria relating to the assigned track. Six are defined below, each with a target set before the work began and the result achieved.
 
| # | Criterion | Target | Result | Met |
| --- | --- | --- | --- | --- |
| 1 | Every headline figure on the dashboard reconciles with an independent SQL calculation against the source data | 8 of 8 reconcilable checks match exactly | 8 of 8 match | Yes |
| 2 | Review records counted three independent ways agree exactly | Raw table, `review_counts` and `review_activity` all return the same total | All three return 5,373,143 | Yes |
| 3 | No cross-currency price figure can appear on the dashboard, including by accident | With more than one currency in scope, every price measure returns blank | `Median Price (Guarded)` returns blank, `Currency Context` reads "mixed currencies" | Yes |
| 4 | Filters propagate correctly on every page | Every slicer selection changes every dependent visual, and per-city figures match SQL | 7 of 7 filter tests pass | Yes |
| 5 | Coverage of the questions set in Track A Task 2 | At least 6 of the 10 questions answered, each with a KPI, a calculation method and a business interpretation | 8 answered, documented in `kpi_definitions.md` | Yes |
| 6 | The analysis is reproducible from the raw files by a third party | A reviewer running the numbered scripts in order reproduces every figure in these documents | Pipeline runs end to end from `data/raw` with no manual step except completing `city_currency.csv` | Yes |
 
## How each was measured
 
**Criterion 1 and 2.** `scripts/04_validation_numbers.py` calculates each figure directly in DuckDB against the source data, with no reference to Power BI. The results were compared against the dashboard cards with all filters cleared. The full table is in
`validation_evidence.md`.
 
**Criterion 3.** Two DAX measures implement this. `Currency Context` reports the currency in scope, or "mixed currencies" when more than one is present. `Median Price (Guarded)` returns BLANK whenever more than one currency code is in scope. The city slicer on the pricing page is set to single select. Because the guard is written against currency rather than city, selecting Paris and Rome together is correctly permitted: both use the euro.
 
**Criterion 4.** Seven filter tests were run and recorded in `validation_evidence.md`, covering all four pages.
 
**Criterion 5.** Eight questions are documented in `kpi_definitions.md`, each with a KPI name, the DAX used, the visual it appears on, the business interpretation and the limitation that applies.
 
**Criterion 6.** The five numbered scripts run in sequence from the four supplied files. The only manual step is completing the currency codes in `city_currency.csv`, which cannot be derived from the data because the source contains no currency field. That step is documented in the README.
 
## A criterion that was not met, and why
 
A seventh criterion was considered and dropped: showing price comparisons across all ten cities on a single chart. The supplied data cannot support it, because prices are in eight different currencies with no currency field and no exchange rates were applied. Two ratio-based comparisons were used instead, the entire-place premium over a private room and the price increase from two guests to eight guests, both of which are currency free and therefore valid across all ten markets.
 