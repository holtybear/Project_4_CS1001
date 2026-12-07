from data import CountyDemographics


# Part 1
# Purpose: compute the total 2014 population across a collection of counties.
# Input: counties, a list of CountyDemographics objects.
# Output: the sum of each county's 2014 population, as an int (0 for an
#   empty list).
def population_total(counties: list[CountyDemographics]) -> int:
    total = 0
    for county in counties:
        total = total + county.population['2014 Population']
    return total


# Part 2
# Purpose: keep only the counties in a given state.
# Input: counties, a list of CountyDemographics objects.
# Input: state, a two-letter state abbreviation.
# Output: a new list of the counties whose state matches, in original order.
def filter_by_state(counties: list[CountyDemographics],
                    state: str) -> list[CountyDemographics]:
    return [county for county in counties if county.state == state]


# Helper: estimated subpopulation for one percentage in one category.
# Input: counties, a list of CountyDemographics objects.
# Input: category, the name of the attribute dictionary ('education', ...).
# Input: key, the percentage key within that dictionary.
# Output: the sum over counties of 2014 population * percentage / 100.
#   Counties that do not have the key contribute 0.
def _population_by(counties: list[CountyDemographics],
                   category: str, key: str) -> float:
    total = 0.0
    for county in counties:
        values = getattr(county, category)
        if key in values:
            total = total + county.population['2014 Population'] * values[key] / 100
    return total


# Helper: percentage of the total population for one key in one category.
# Input: counties, a list of CountyDemographics objects.
# Input: category, the name of the attribute dictionary.
# Input: key, the percentage key within that dictionary.
# Output: 100 * estimated subpopulation / total population, or 0 if the
#   total population is 0.
def _percent_by(counties: list[CountyDemographics],
                category: str, key: str) -> float:
    total = population_total(counties)
    if total == 0:
        return 0
    return _population_by(counties, category, key) / total * 100


# Part 3
# Purpose: estimate the 2014 population with a given education level.
# Input: counties, a list of CountyDemographics objects.
# Input: education, an education key such as "Bachelor's Degree or Higher".
# Output: the estimated subpopulation as a float.
def population_by_education(counties: list[CountyDemographics],
                            education: str) -> float:
    return _population_by(counties, 'education', education)


# Purpose: estimate the 2014 population of a given ethnicity.
# Input: counties, a list of CountyDemographics objects.
# Input: ethnicity, an ethnicity key such as "Asian Alone".
# Output: the estimated subpopulation as a float.
def population_by_ethnicity(counties: list[CountyDemographics],
                            ethnicity: str) -> float:
    return _population_by(counties, 'ethnicities', ethnicity)


# Purpose: estimate the 2014 population below the poverty level.
# Input: counties, a list of CountyDemographics objects.
# Output: the estimated subpopulation as a float.
def population_below_poverty_level(counties: list[CountyDemographics]) -> float:
    return _population_by(counties, 'income', 'Persons Below Poverty Level')


# Part 4
# Purpose: percentage of the total population with a given education level.
# Input: counties, a list of CountyDemographics objects.
# Input: education, an education key.
# Output: the population-weighted percentage as a float (0 if no population).
def percent_by_education(counties: list[CountyDemographics],
                         education: str) -> float:
    return _percent_by(counties, 'education', education)


# Purpose: percentage of the total population of a given ethnicity.
# Input: counties, a list of CountyDemographics objects.
# Input: ethnicity, an ethnicity key.
# Output: the population-weighted percentage as a float (0 if no population).
def percent_by_ethnicity(counties: list[CountyDemographics],
                         ethnicity: str) -> float:
    return _percent_by(counties, 'ethnicities', ethnicity)


# Purpose: percentage of the total population below the poverty level.
# Input: counties, a list of CountyDemographics objects.
# Output: the population-weighted percentage as a float (0 if no population).
def percent_below_poverty_level(counties: list[CountyDemographics]) -> float:
    return _percent_by(counties, 'income', 'Persons Below Poverty Level')


# Part 5
# Purpose: keep counties whose education percentage is strictly above a
#   threshold.
# Input: counties, a list of CountyDemographics objects.
# Input: education, an education key.
# Input: threshold, a percentage.
# Output: a new list of the matching counties, in original order.
def education_greater_than(counties: list[CountyDemographics], education: str,
                           threshold: float) -> list[CountyDemographics]:
    return [c for c in counties
            if education in c.education and c.education[education] > threshold]


# Purpose: keep counties whose education percentage is strictly below a
#   threshold.
# Input: counties, education key, threshold (as above).
# Output: a new list of the matching counties, in original order.
def education_less_than(counties: list[CountyDemographics], education: str,
                        threshold: float) -> list[CountyDemographics]:
    return [c for c in counties
            if education in c.education and c.education[education] < threshold]


# Purpose: keep counties whose ethnicity percentage is strictly above a
#   threshold.
# Input: counties, ethnicity key, threshold.
# Output: a new list of the matching counties, in original order.
def ethnicity_greater_than(counties: list[CountyDemographics], ethnicity: str,
                           threshold: float) -> list[CountyDemographics]:
    return [c for c in counties
            if ethnicity in c.ethnicities and c.ethnicities[ethnicity] > threshold]


# Purpose: keep counties whose ethnicity percentage is strictly below a
#   threshold.
# Input: counties, ethnicity key, threshold.
# Output: a new list of the matching counties, in original order.
def ethnicity_less_than(counties: list[CountyDemographics], ethnicity: str,
                        threshold: float) -> list[CountyDemographics]:
    return [c for c in counties
            if ethnicity in c.ethnicities and c.ethnicities[ethnicity] < threshold]


# Purpose: keep counties whose below-poverty percentage is strictly above a
#   threshold.
# Input: counties, a list of CountyDemographics objects.
# Input: threshold, a percentage.
# Output: a new list of the matching counties, in original order.
def below_poverty_level_greater_than(counties: list[CountyDemographics],
                                     threshold: float) -> list[CountyDemographics]:
    return [c for c in counties
            if c.income['Persons Below Poverty Level'] > threshold]


# Purpose: keep counties whose below-poverty percentage is strictly below a
#   threshold.
# Input: counties, a list of CountyDemographics objects.
# Input: threshold, a percentage.
# Output: a new list of the matching counties, in original order.
def below_poverty_level_less_than(counties: list[CountyDemographics],
                                  threshold: float) -> list[CountyDemographics]:
    return [c for c in counties
            if c.income['Persons Below Poverty Level'] < threshold]
