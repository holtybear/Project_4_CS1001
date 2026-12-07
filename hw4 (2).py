import sys

import build_data
import hw3
from data import CountyDemographics


# Fields that may be used in numeric filters, population, and percent
# operations. Each maps "Category.Key" to the attribute dictionary that
# holds it on a CountyDemographics object.
SUPPORTED_FIELDS = {
    "Education.Bachelor's Degree or Higher": 'education',
    'Education.High School or Higher': 'education',
    'Ethnicities.American Indian and Alaska Native Alone': 'ethnicities',
    'Ethnicities.Asian Alone': 'ethnicities',
    'Ethnicities.Black Alone': 'ethnicities',
    'Ethnicities.Hispanic or Latino': 'ethnicities',
    'Ethnicities.Native Hawaiian and Other Pacific Islander Alone': 'ethnicities',
    'Ethnicities.Two or More Races': 'ethnicities',
    'Ethnicities.White Alone': 'ethnicities',
    'Ethnicities.White Alone, not Hispanic or Latino': 'ethnicities',
    'Income.Persons Below Poverty Level': 'income',
}

# Number of arguments (after the operation name) each operation expects.
OPERATION_ARG_COUNTS = {
    'display': 0,
    'filter-state': 1,
    'filter-gt': 2,
    'filter-lt': 2,
    'population-total': 0,
    'population': 1,
    'percent': 1,
}


# Purpose: convert a numeric argument to a float.
# Input: text, the argument as a string.
# Output: the value as a float.
# Raises: ValueError with an informative message if text is not a number.
def parse_number(text: str) -> float:
    try:
        return float(text)
    except ValueError:
        raise ValueError('invalid numeric argument "{}"'.format(text))


# Purpose: check that a field name is supported.
# Input: field, a field name such as "Education.High School or Higher".
# Output: the same field name.
# Raises: ValueError if the field is not one of SUPPORTED_FIELDS.
def check_field(field: str) -> str:
    if field not in SUPPORTED_FIELDS:
        raise ValueError('unsupported field "{}"'.format(field))
    return field


# Purpose: parse one line of an operations file.
# Input: line, one line of text from the file.
# Output: None for a blank line; otherwise a tuple (operation name, list of
#   arguments), with fields as strings and numbers as floats.
# Raises: ValueError with an informative message for an unknown operation,
#   wrong argument count, unsupported field, invalid number, or missing
#   state abbreviation.
def parse_operation(line: str) -> tuple[str, list] | None:
    if line.strip() == '':
        return None
    parts = [part.strip() for part in line.split(':')]
    name = parts[0]
    args = parts[1:]
    if name not in OPERATION_ARG_COUNTS:
        raise ValueError('unknown operation "{}"'.format(name))
    expected = OPERATION_ARG_COUNTS[name]
    if len(args) != expected:
        raise ValueError('"{}" expects {} argument(s) but got {}'.format(
            name, expected, len(args)))
    if name == 'filter-state':
        if args[0] == '':
            raise ValueError('missing state abbreviation')
        return (name, [args[0]])
    if name in ('filter-gt', 'filter-lt'):
        return (name, [check_field(args[0]), parse_number(args[1])])
    if name in ('population', 'percent'):
        return (name, [check_field(args[0])])
    return (name, [])


# Purpose: split a supported field into its key within the attribute
#   dictionary.
# Input: field, a supported field name.
# Output: the key after the first period, e.g. "Asian Alone".
def field_key(field: str) -> str:
    return field.split('.', 1)[1]


# Purpose: keep counties whose field value is strictly greater (or less)
#   than a threshold, using the Project 3 filter functions.
# Input: counties, a list of CountyDemographics objects.
# Input: field, a supported field name.
# Input: threshold, a number.
# Input: greater, True for "greater than", False for "less than".
# Output: a new list of the matching counties.
def filter_by_field(counties: list[CountyDemographics], field: str,
                    threshold: float, greater: bool) -> list[CountyDemographics]:
    category = SUPPORTED_FIELDS[field]
    key = field_key(field)
    if category == 'education':
        if greater:
            return hw3.education_greater_than(counties, key, threshold)
        return hw3.education_less_than(counties, key, threshold)
    if category == 'ethnicities':
        if greater:
            return hw3.ethnicity_greater_than(counties, key, threshold)
        return hw3.ethnicity_less_than(counties, key, threshold)
    if greater:
        return hw3.below_poverty_level_greater_than(counties, threshold)
    return hw3.below_poverty_level_less_than(counties, threshold)


# Purpose: estimate the 2014 subpopulation for a field, using Project 3.
# Input: counties, a list of CountyDemographics objects.
# Input: field, a supported field name.
# Output: the estimated subpopulation as a float.
def population_for_field(counties: list[CountyDemographics],
                         field: str) -> float:
    category = SUPPORTED_FIELDS[field]
    key = field_key(field)
    if category == 'education':
        return hw3.population_by_education(counties, key)
    if category == 'ethnicities':
        return hw3.population_by_ethnicity(counties, key)
    return hw3.population_below_poverty_level(counties)


# Purpose: compute the population-weighted percentage for a field, using
#   Project 3.
# Input: counties, a list of CountyDemographics objects.
# Input: field, a supported field name.
# Output: the percentage as a float.
# Raises: ValueError if the total population is zero (percentage undefined).
def percent_for_field(counties: list[CountyDemographics], field: str) -> float:
    if hw3.population_total(counties) == 0:
        raise ValueError('percentage is undefined because the current '
                         'population is 0')
    category = SUPPORTED_FIELDS[field]
    key = field_key(field)
    if category == 'education':
        return hw3.percent_by_education(counties, key)
    if category == 'ethnicities':
        return hw3.percent_by_ethnicity(counties, key)
    return hw3.percent_below_poverty_level(counties)


# Purpose: build a readable multi-line description of one county.
# Input: county, a CountyDemographics object.
# Output: a string with the county name, state, and demographic information.
def format_county(county: CountyDemographics) -> str:
    lines = ['{}, {}'.format(county.county, county.state)]
    lines.append('  2014 Population: {}'.format(
        county.population['2014 Population']))
    for label, values in (('Education', county.education),
                          ('Ethnicities', county.ethnicities),
                          ('Income', county.income)):
        for key in values:
            lines.append('  {}.{}: {}'.format(label, key, values[key]))
    return '\n'.join(lines)


# Purpose: execute one parsed operation on the current list of counties.
# Input: counties, the current list of CountyDemographics objects.
# Input: operation, a tuple (operation name, arguments) from parse_operation.
# Output: a tuple (new current list, text to print). Filters return a new
#   list; every other operation returns the same list unchanged.
# Raises: ValueError if a percentage is requested for zero population.
def execute_operation(counties: list[CountyDemographics],
                      operation: tuple[str, list]
                      ) -> tuple[list[CountyDemographics], str]:
    name, args = operation
    if name == 'display':
        return (counties, '\n'.join(format_county(c) for c in counties))
    if name == 'filter-state':
        result = hw3.filter_by_state(counties, args[0])
        return (result, 'Filter: state == {} ({} entries)'.format(
            args[0], len(result)))
    if name in ('filter-gt', 'filter-lt'):
        greater = name == 'filter-gt'
        result = filter_by_field(counties, args[0], args[1], greater)
        return (result, 'Filter: {} {} {} ({} entries)'.format(
            args[0], 'gt' if greater else 'lt', args[1], len(result)))
    if name == 'population-total':
        return (counties, '2014 population: {}'.format(
            hw3.population_total(counties)))
    if name == 'population':
        return (counties, '2014 {} population: {}'.format(
            args[0], population_for_field(counties, args[0])))
    return (counties, '2014 {} percentage: {}'.format(
        args[0], percent_for_field(counties, args[0])))


# Purpose: read every line of an operations file.
# Input: path, the path to the operations file.
# Output: a list of the file's lines.
# Raises: OSError if the file cannot be opened.
def read_operations(path: str) -> list[str]:
    with open(path) as file:
        return file.readlines()


# Purpose: parse and execute every operation, printing results and errors.
# Input: counties, the starting list of CountyDemographics objects.
# Input: lines, the lines of the operations file.
# Output: the final current list of counties (results are printed).
def process_operations(counties: list[CountyDemographics],
                       lines: list[str]) -> list[CountyDemographics]:
    current = counties
    for line_number, line in enumerate(lines, start=1):
        try:
            operation = parse_operation(line)
            if operation is None:
                continue
            current, output = execute_operation(current, operation)
            if output != '':
                print(output)
        except ValueError as error:
            print('Error on line {}: {}'.format(line_number, error))
    return current


# Purpose: run the operations processor from the command line.
# Input: none (reads sys.argv).
# Output: none (prints results; exits on a usage or file error).
def main() -> None:
    if len(sys.argv) != 2:
        print('Usage: python hw4.py <operations file>')
        sys.exit(1)
    try:
        lines = read_operations(sys.argv[1])
    except OSError as error:
        print('Error: cannot open "{}": {}'.format(sys.argv[1],
                                                    error.strerror))
        sys.exit(1)
    counties = build_data.get_data()
    print('{} entries loaded'.format(len(counties)))
    process_operations(counties, lines)


if __name__ == '__main__':
    main()
