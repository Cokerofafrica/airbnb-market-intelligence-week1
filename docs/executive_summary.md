# Executive Summary
 
Airbnb Market Intelligence, Listing Pricing and Guest Experience
Analytics Platform
 
AnalystLab Africa Experience Lab, Week 1, Track A, Data Analytics
 
Author: AYODEJI OLUWASEUN TEMITOPE
 
---
 
## Purpose
 
This analysis covers 279,712 Airbnb listings across ten cities, held by 182,024 hosts, together with 5,373,143 historical review records.
 
It describes how listings are distributed, what drives advertised prices inside each market, how concentrated host ownership is, where review activity actually occurs, and what the available quality indicators can and cannot tell a stakeholder.
 
All price figures are stated in the local currency of their own city. The supplied data contains no currency field and the ten cities use eight different currencies, so no price amount is comparable across cities. Two findings below use ratios instead, which carry no currency and are therefore valid across all ten markets.
 
---
 
## Findings
 
### Finding 1: The entire home dominates overall, but the mix differs so sharply by city that a single market strategy would fail
 
Entire places make up 65.1 percent of all listings and private rooms 31.1 percent. That headline hides a wide spread. In Paris, 85.6 percent of listings are entire places. In Hong Kong only 36.5 percent are, with private rooms forming the majority of that market. New York, Istanbul and Mexico City sit close to an even split.
 
A single property type, the entire apartment, accounts for 49.7 percent of every listing in the dataset. The second most common, a private room
in an apartment, accounts for 16.9 percent. Between them those two formats are two thirds of the entire market.
 
**Why it matters:** the standard product a new listing competes against is not the same in Paris as it is in Hong Kong, so any benchmark built on
pooled data would mislead in both.
 
### Finding 2: The price premium for privacy varies more than twofold across markets, and this comparison is currency free
 
An entire place costs 2.59 times more than a private room in Sydney, 2.38 times more in Mexico City and 2.33 times more in New York. At the other
end, Bangkok's premium is just 1.19 times and Paris and Rome sit at around 1.55 times.
 
Because this is a ratio of two prices in the same currency, it is one of only two price comparisons in this project that are valid across all ten
cities.
 
**Why it matters:** in Sydney the decision to let a whole property rather than a room changes the asking price by a factor of two and a half. In Bangkok it barely changes it at all, so the capacity given up is not being compensated.
 
### Finding 3: Market size and host professionalisation move in opposite directions
 
Paris is the largest market at 64,690 listings, 23.1 percent of the dataset, yet it is the most fragmented, with 1.25 listings per host. Hong Kong is the smallest at 7,087 listings, 2.5 percent, yet the most concentrated, at 3.46 listings per host. Bangkok and Rome also run high, at 2.33 and 1.89.
 
Across the whole dataset, 150,165 hosts, which is 82.5 percent of all hosts, own exactly one listing, and between them they hold 53.7 percent of the market. At the other extreme, 483 hosts own more than twenty listings each and hold 8.3 percent of the market on their own. Hosts with six or more listings number 4,367, which is 2.4 percent of hosts, and they control 20.8 percent of all listings.
 
**Why it matters:** one listing in five is operated at commercial scale.
A stakeholder entering Hong Kong or Bangkok competes mainly against professional operators. In Paris they compete against individuals.
 
### Finding 4: Listings cluster far more tightly inside cities than across them
 
More than half of Rome's entire market, 14,874 of 27,647 listings or 53.8 percent, sits in a single neighbourhood, I Centro Storico. Cuauhtemoc holds 38.0 percent of Mexico City. Copacabana holds 29.0 percent of Rio de Janeiro and Beyoglu 27.2 percent of Istanbul. Paris is the exception even internally: its four largest neighbourhoods together account for only 35.4 percent of the city.
 
**Why it matters:** city level averages conceal intense local saturation.
A listing in Rome is not competing with Rome, it is competing with fourteen thousand near neighbours.
 
### Finding 5: Capacity drives price far more steeply in some markets than others
 
Within every city, median advertised price rises consistently with the number of guests a listing accommodates. The slope differs greatly. Going from a two guest listing to an eight guest listing multiplies the median price by 6.45 times in Sydney and 6.00 times in Cape Town, but only 2.46 times in Rome and 2.33 times in Hong Kong.
 
Hong Kong also breaks the pattern at the top end, where eight guest listings carry a lower median than seven guest listings. That group holds only 165 listings, so the reversal most likely reflects a thin sample rather than a real effect.
 
**Why it matters:** in Sydney and Cape Town, capacity is the strongest single lever on asking price. In Rome and Hong Kong, adding capacity returns comparatively little.
 
### Finding 6: Review activity bears almost no relation to market size, and Rome is the outlier
 
Rome holds 9.9 percent of all listings but generates 20.7 percent of all review records, 1,113,360 of them. That is nearly as many as Paris, which has 2.3 times more listings. Measured per listing, Rome records 40.3 reviews against Paris at 18.8.
 
The spread across the ten cities is more than fivefold. Rome leads at 40.3 reviews per listing, followed by Mexico City at 23.8 and New York at 22.9. Istanbul sits last at 7.9, holding 8.8 percent of the listings but producing only 3.6 percent of the reviews.
 
**Why it matters:** listing count measures supply. Review activity is the closest available proxy for how much of that supply actually gets used. A market can be large and quiet, as Istanbul is, or compact and intensely active, as Rome is. Judging a market on listing count alone would rank these two the wrong way round.
 
### Finding 7: A quarter to a half of every market has never been reviewed at all
 
Even in the most active markets, a large share of listings carry no review record. Rome and Paris are the best covered at 76.7 and 76.1 percent of listings having at least one review. Istanbul is the worst at 47.6 percent, meaning more than half of its listings have never been reviewed. Hong Kong sits at 54.6 percent and Bangkok at 59.1 percent.
 
**Why it matters:** these listings are advertised supply that shows no evidence of ever having been used. Any average calculated per listing, including price, is partly describing properties that may never have been booked.
 
### Finding 8: The quality indicators available are too compressed to separate listings from one another
 
Average review scores rise with review volume but flatten quickly.
Listings with one to five reviews average 91.9, those with six to twenty average 94.0, those with twenty one to fifty average 94.6, and everything above that sits between 94.7 and 94.8. The entire range across every band is under three points on a hundred point scale.
 
Room type shows the same compression, from 93.7 for an entire place down to 90.7 for a hotel room. Host response rates fall between 83.0 and 90.8 percent in every city without exception. What varies is not the rate but how often it is recorded: Hong Kong has it for 83.8 percent of listings, Paris for only 36.1 percent.
 
Superhost status is the one indicator that does discriminate, ranging from 12.1 percent of listings in Sydney and 12.5 percent in Paris up to 31.9 percent in Mexico City.
 
**Why it matters:** scores and response rates work as a minimum threshold, not as a ranking signal. Choosing between two listings rated 94.6 and 94.8 is choosing on noise.
 
### Finding 9: The market grew almost sixfold in four years, then lost half its activity in a single year
 
Review activity rose from 280,332 records in 2015 to 1,633,550 in 2019, a 5.8 times increase. In 2020 it fell to 755,324, a drop of 53.8 percent against the previous year. The extract ends in early 2021.
 
Seasonality across the pooled data is mild. October is the busiest month at 552,877 reviews and April the quietest at 375,740, a ratio of only 1.47. Part of that flatness is structural: the ten cities span both hemispheres, so the southern summer in Sydney, Cape Town and Rio offsets the northern summer elsewhere.
 
**Why it matters:** this is historical data covering a severe market disruption. The 2020 collapse is visible in the record and should not be read as a market trend.
 
---
 
## Recommendations
 
### Recommendation 1: Judge market attractiveness on review activity per listing, not on listing count
 
**Evidence:** Finding 6. Rome produces 40.3 reviews per listing against Istanbul's 7.9, a fivefold difference, despite Istanbul having only slightly fewer listings than Rome. Finding 7 shows the same pattern from the other side, with 52.4 percent of Istanbul's listings never reviewed against 23.3 percent of Rome's.
 
**Proposed action:** rank candidate markets on reviews per listing and on the share of listings with any review, and treat listing count as a measure of competition rather than of opportunity. On that basis Rome, Mexico City and New York look materially more active than their listing counts suggest, and Istanbul materially less.
 
**How to evaluate it:** recalculate both measures when a later extract becomes available. If a market's reviews per listing rises while its listing count is flat, existing supply is being used more intensively, which is the signal that matters.
 
### Recommendation 2: Select an entry format on the privacy premium and the capacity slope
 
**Evidence:** Findings 2 and 5. Sydney returns a 2.59 times premium for an entire place over a private room and a 6.45 times premium for eight guests over two. Rome returns 1.57 and 2.46 on the same two measures. Both are ratios within a single currency, so the comparison holds across all ten cities.
 
**Proposed action:** for an entire property or a larger capacity listing, prioritise Sydney, Cape Town and Mexico City. For a single room, the difference between markets is far smaller, and Bangkok in particular offers almost no premium for giving up the whole property.
 
**How to evaluate it:** track both ratios as new extracts arrive. If a market's privacy premium compresses towards 1.5, the advantage of letting a whole property there has eroded and the recommendation should be revisited.
 
### Recommendation 3: Compete on recognised service quality in the largest markets, where it is scarcest
 
**Evidence:** Finding 8. Sydney and Paris, the first and third largest markets, have the lowest superhost shares at 12.1 and 12.5 percent. Paris also has the thinnest response rate coverage at 36.1 percent of listings, meaning most Paris hosts have no recorded responsiveness at all.
 
**Proposed action:** in Paris and Sydney, treat superhost status and a recorded response rate as the differentiator, because fewer than one listing in eight currently carries the former. In Mexico City, where almost a third of listings are already superhost, the same effort buys much less distinction and competition should rest on price or property characteristics instead.
 
**How to evaluate it:** measure whether listings that gain superhost status and a recorded response rate subsequently accumulate reviews faster than comparable listings that do not. This test needs a second time period, which the current extract does not provide.
 
### Recommendation 4: Analyse and target at neighbourhood level, not city level
 
**Evidence:** Finding 4. A single neighbourhood holds 53.8 percent of Rome's listings and 38.0 percent of Mexico City's. City level medians average across saturated cores and quiet peripheries as though they were one market.
 
**Proposed action:** run supply and pricing analysis at neighbourhood level for any entry or pricing decision, using `neighbourhood`, which is complete for all 279,712 listings. Do not use `district`, which is populated for 37,012 listings, exactly New York's count, and is therefore available for one city only.
 
**How to evaluate it:** compare the spread of median price across neighbourhoods within one city against the city wide median. Where the neighbourhood spread is wide, the city figure is not a usable benchmark and the neighbourhood view has demonstrably added information.
 
---
 
## What this analysis does not establish
 
The supplied data records advertised prices and review activity. It does not record bookings, completed stays, occupancy or money received. No figure here should be read as revenue, income or profit.
 
Review count measures how much review activity a listing has accumulated over its lifetime. It does not measure guest satisfaction, and older listings accumulate more reviews regardless of quality. The Reviews file contains no written comments, so no sentiment analysis has been attempted and none is possible from this data.
 
Every relationship described above is an association between recorded fields. None of it demonstrates cause.
 
The record ends in early 2021 and covers a period of severe disruption,with review activity falling 53.8 percent in 2020. These are historical figures and should not be read as describing the market today.
 
Coverage is uneven. Host response rate is recorded for 53.96 percent of listings, host acceptance rate for 59.57 percent, and review scores for 67.32 percent, and all three vary substantially by city. Listing counts are also uneven, with Paris at 23.1 percent of the dataset and Hong Kong at 2.5 percent, so any figure pooled across cities is weighted towards Paris.
 
One listing carries a review score while having no review record in the supplied extract. It is a single row out of 279,712 and has no material effect on any figure above, but it is noted rather than silently corrected.
 
The Reviews file initially supplied for this project contained 1,048,575 records rather than the stated 5,373,143. That figure is the Microsoft Excel worksheet row limit, indicating the file had been truncated by being opened and saved in a spreadsheet before distribution, and the surviving records covered Paris alone. A clean copy was obtained and all review figures above are calculated from the complete 5,373,143 records.
 