import unittest

from fixtures import baker_street, casebook, witness_statements
from theme import Theme
from theme_size import size_text


class SizeTextTest(unittest.TestCase):
    def test_a_theme_at_the_floor_of_each_is_fine(self):
        theme = Theme(casebook.EVEN)
        text = size_text(theme, messages_a_week=1)

        expected = (
            "fine: 2 perspectives and 3 references; "
            "the floor is 2 of each and the aim 4"
        )
        self.assertEqual(expected, text)

    def test_a_theme_short_of_one_role_is_thin(self):
        theme = Theme(witness_statements.OPTIONS)
        text = size_text(theme, messages_a_week=1)

        expected = (
            "thin: 4 perspectives and 0 references; "
            "the floor is 2 of each and the aim 4"
        )
        self.assertEqual(expected, text)

    def test_an_entry_in_both_roles_counts_in_each(self):
        theme = Theme(baker_street.OPTIONS)
        text = size_text(theme, messages_a_week=1)

        expected = (
            "fine: 2 perspectives and 2 references; "
            "the floor is 2 of each and the aim 4"
        )
        self.assertEqual(expected, text)

    def test_an_entry_that_weighs_0_is_not_counted(self):
        theme = Theme(casebook.WEIGHTED)
        text = size_text(theme, messages_a_week=1)

        expected = (
            "thin: 3 perspectives and 0 references; "
            "the floor is 2 of each and the aim 4"
        )
        self.assertEqual(expected, text)
