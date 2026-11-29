import unittest

from fixtures import casebook, repertory
from picker import reporting_failures
from theme import Theme
from variety import Variety, parser


class EffectiveCountTest(unittest.TestCase):
    def test_equally_likely_entries_count_as_themselves(self):
        variety = Variety.of(Theme(repertory.OPTIONS), messages_a_week=1)

        self.assertAlmostEqual(8, variety.perspectives)
        self.assertAlmostEqual(12, variety.references)

    def test_a_heavier_entry_makes_a_role_count_as_fewer(self):
        variety = Variety.of(Theme(casebook.WEIGHTED), messages_a_week=1)

        self.assertLess(variety.perspectives, 3)


class ThinTest(unittest.TestCase):
    def test_twice_as_many_of_each_as_messages_a_week_is_enough(self):
        variety = Variety.of(Theme(repertory.OPTIONS), messages_a_week=4)

        self.assertFalse(variety.is_thin)

    def test_fewer_than_twice_as_many_is_thin(self):
        variety = Variety.of(Theme(repertory.OPTIONS), messages_a_week=5)

        self.assertTrue(variety.is_thin)


class TextTest(unittest.TestCase):
    def test_a_thin_theme_says_what_it_has_and_needs(self):
        variety = Variety.of(Theme(repertory.OPTIONS), messages_a_week=5)

        expected = (
            "thin: about 8 perspectives and 12 references; 5 messages a "
            "week need 10 of each, and do best with 20"
        )
        self.assertEqual(expected, variety.text())


class ReportingFailuresTest(unittest.TestCase):
    def test_a_missing_messages_a_week_flag_fails_naming_it(self):
        args = ["check", "--options", str(repertory.OPTIONS)]

        with self.assertRaises(SystemExit) as exited:
            with reporting_failures():
                parser().parse_args(args)

        why = "the following arguments are required: --messages-a-week"
        expected = f"Picker FAILED: ArgumentError: {why}"
        self.assertEqual(expected, exited.exception.code)
