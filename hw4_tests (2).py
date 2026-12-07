import unittest

import data
import hw4


# Small, controlled data for testing. Do not modify these objects in tests.
def make_county(name: str, state: str, population: int, bachelors: float,
                high_school: float, asian: float,
                poverty: float) -> data.CountyDemographics:
    return data.CountyDemographics(
        {},
        name,
        {"Bachelor's Degree or Higher": bachelors,
         'High School or Higher': high_school},
        {'Asian Alone': asian},
        {'Persons Below Poverty Level': poverty},
        {'2014 Population': population},
        state)


county_a = make_county('A County', 'CA', 1000, 30.0, 90.0, 10.0, 12.0)
county_b = make_county('B County', 'CA', 3000, 50.0, 80.0, 20.0, 20.0)
county_c = make_county('C County', 'NV', 2000, 40.0, 70.0, 5.0, 10.0)
counties = [county_a, county_b, county_c]


class TestHw4(unittest.TestCase):

    # parse_number
    def test_parse_number_valid(self):
        self.assertAlmostEqual(60.5, hw4.parse_number('60.5'))

    def test_parse_number_invalid(self):
        with self.assertRaises(ValueError):
            hw4.parse_number('burrito')

    # check_field
    def test_check_field_supported(self):
        self.assertEqual('Ethnicities.Asian Alone',
                         hw4.check_field('Ethnicities.Asian Alone'))

    def test_check_field_unsupported(self):
        with self.assertRaises(ValueError):
            hw4.check_field('Education.High School or')

    # parse_operation
    def test_parse_operation_filter_gt(self):
        self.assertEqual(
            ('filter-gt', ["Education.Bachelor's Degree or Higher", 60.0]),
            hw4.parse_operation(
                "filter-gt:Education.Bachelor's Degree or Higher:60\n"))

    def test_parse_operation_strips_whitespace(self):
        self.assertEqual(('filter-state', ['CA']),
                         hw4.parse_operation('  filter-state : CA  \n'))

    def test_parse_operation_blank_line(self):
        self.assertEqual(None, hw4.parse_operation('   \n'))

    def test_parse_operation_no_arguments(self):
        self.assertEqual(('display', []), hw4.parse_operation('display'))

    def test_parse_operation_unknown(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation('invalid:Education.High School or Higher:10')

    def test_parse_operation_wrong_argument_count(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation(
                'filter-lt:Education.High School or Higher:10:12')

    def test_parse_operation_missing_state(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation('filter-state:')

    def test_parse_operation_invalid_number(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation(
                'filter-gt:Education.High School or Higher:burrito')

    # field_key
    def test_field_key_education(self):
        self.assertEqual('High School or Higher',
                         hw4.field_key('Education.High School or Higher'))

    def test_field_key_with_comma(self):
        self.assertEqual(
            'White Alone, not Hispanic or Latino',
            hw4.field_key('Ethnicities.White Alone, not Hispanic or Latino'))

    # filter_by_field
    def test_filter_by_field_greater_is_strict(self):
        result = hw4.filter_by_field(
            counties, "Education.Bachelor's Degree or Higher", 40.0, True)
        self.assertEqual([county_b], result)

    def test_filter_by_field_less_poverty(self):
        result = hw4.filter_by_field(
            counties, 'Income.Persons Below Poverty Level', 15.0, False)
        self.assertEqual([county_a, county_c], result)

    def test_filter_by_field_empty_result(self):
        self.assertEqual([], hw4.filter_by_field(
            counties, 'Ethnicities.Asian Alone', 50.0, True))

    # population_for_field
    def test_population_for_field_education(self):
        # 1000*0.30 + 3000*0.50 + 2000*0.40 = 2600
        self.assertAlmostEqual(2600.0, hw4.population_for_field(
            counties, "Education.Bachelor's Degree or Higher"))

    def test_population_for_field_empty(self):
        self.assertAlmostEqual(0.0, hw4.population_for_field(
            [], 'Income.Persons Below Poverty Level'))

    # percent_for_field
    def test_percent_for_field_poverty(self):
        # (120 + 600 + 200) / 6000 * 100 = 15.333...
        self.assertAlmostEqual(15.333333333, hw4.percent_for_field(
            counties, 'Income.Persons Below Poverty Level'))

    def test_percent_for_field_zero_population(self):
        with self.assertRaises(ValueError):
            hw4.percent_for_field([], 'Ethnicities.Asian Alone')

    # format_county
    def test_format_county_includes_name_and_state(self):
        text = hw4.format_county(county_a)
        self.assertEqual('A County, CA', text.split('\n')[0])

    def test_format_county_includes_demographics(self):
        text = hw4.format_county(county_c)
        self.assertTrue('Ethnicities.Asian Alone: 5.0' in text)

    # execute_operation
    def test_execute_operation_chained_filters(self):
        current, message = hw4.execute_operation(
            counties, ('filter-state', ['CA']))
        self.assertEqual('Filter: state == CA (2 entries)', message)
        current, message = hw4.execute_operation(
            current, ('filter-gt', ['Education.High School or Higher', 85.0]))
        self.assertEqual([county_a], current)
        self.assertEqual(
            'Filter: Education.High School or Higher gt 85.0 (1 entries)',
            message)

    def test_execute_operation_population_total_keeps_list(self):
        current, message = hw4.execute_operation(
            counties, ('population-total', []))
        self.assertTrue(current is counties)
        self.assertEqual('2014 population: 6000', message)

    def test_execute_operation_does_not_modify_input(self):
        hw4.execute_operation(counties, ('filter-state', ['NV']))
        self.assertEqual([county_a, county_b, county_c], counties)

    # process_operations
    def test_process_operations_skips_errors(self):
        lines = ['filter-gt:Education.High School or Higher:burrito\n',
                 '\n',
                 'filter-state:CA\n']
        self.assertEqual([county_a, county_b],
                         hw4.process_operations(counties, lines))

    def test_process_operations_empty_result(self):
        lines = ['filter-state:ZZ\n',
                 'percent:Ethnicities.Asian Alone\n']
        self.assertEqual([], hw4.process_operations(counties, lines))


if __name__ == '__main__':
    unittest.main()
