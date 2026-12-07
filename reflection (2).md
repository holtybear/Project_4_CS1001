# Data Reflection

## Results

| File | Counties selected | Population below poverty level |
| --- | --- | --- |
| `task2_a.ops` (High School or Higher < 80%) | 767 | 21.10% |
| `task2_b.ops` (Bachelor's Degree or Higher > 40%) | 124 | 11.07% |
| `task2_c.ops` (Hispanic or Latino > 40%) | 145 | 19.80% |
| `task2_d.ops` (Hispanic or Latino < 40%) | 2997 | 14.75% |

Each result is the estimated percentage of the 2014 population living below the poverty level, across all of the counties that passed the filter. It is computed as 100 × (sum of each county's 2014 population × its poverty percentage ÷ 100) ÷ (total 2014 population of those counties). It is not an average of the county percentages. For reference, the figure for all 3143 counties is 15.37%.

- **A** measures poverty in counties where fewer than 80% of adults finished high school.
- **B** measures poverty in counties where more than 40% of adults have a bachelor's degree or higher.
- **C** measures poverty in counties where more than 40% of residents are Hispanic or Latino.
- **D** measures poverty in counties where less than 40% of residents are Hispanic or Latino.

## Why this cannot show individual or causal relationships

These filters select counties, not people. The results show that counties with lower high school completion have a higher combined poverty rate. They do not show that the individuals without a high school diploma are the ones in poverty. That mistake is the ecological fallacy. The data also cannot explain why the pattern exists. Other factors that vary by county, such as local job markets, cost of living, urban versus rural setting, or regional history, could affect both education levels and poverty. This is an association, not a cause.

## A limitation

The population estimates combine 2014 population counts with percentages that come from multi-year survey averages. Each county's percentage is applied to its whole population, which hides variation inside the county. The results are therefore estimates, not exact counts of people.

## Additional information that would help

Individual-level or household-level data, such as anonymized census microdata linking each person's education, ethnicity and income, would help investigate these results. It would show whether the county-level patterns also hold for individuals. Data on local cost of living or unemployment would also help separate education and ethnicity from other economic factors.

No selection in this project had zero population, so no percentage was undefined.
