import unittest

from fixtures import baker_street, casebook
from picker import Picker, Turns, pick_text, reporting_failures
from theme import Theme

SEED = 3
RUNS = 10


def seeded_theme(theme):
    return Theme(theme, seed=SEED)


class PickTest(unittest.TestCase):
    def test_the_same_seed_gives_the_same_picks(self):
        first_theme = seeded_theme(casebook.EVEN)
        first_picker = Picker(first_theme)
        second_theme = seeded_theme(casebook.EVEN)
        second_picker = Picker(second_theme)

        first = [first_picker.pick() for _ in range(RUNS)]
        second = [second_picker.pick() for _ in range(RUNS)]

        self.assertEqual(first, second)

    def test_each_pick_draws_again(self):
        theme = seeded_theme(casebook.EVEN)
        picker = Picker(theme)

        picks = {picker.pick() for _ in range(RUNS)}

        self.assertGreater(len(picks), 1)

    def test_no_entry_comes_back_while_another_can_take_its_place(self):
        theme = seeded_theme(casebook.EVEN)
        picker = Picker(theme)
        picks = [picker.pick() for _ in range(3)]
        names = [tuple(option.name for option in pick) for pick in picks]

        expected = [
            ("characters/host", "scenes/dusk"),
            ("narrators/chorus", "scenes/noon"),
            ("characters/host", "scenes/dawn"),
        ]
        self.assertEqual(expected, names)

    def test_an_entry_waits_its_turn_in_either_role(self):
        theme = seeded_theme(baker_street.OPTIONS)
        picker = Picker(theme)
        picks = [picker.pick() for _ in range(2)]
        names = [tuple(option.name for option in pick) for pick in picks]

        expected = [
            ("characters/detective", "scenes/stakeout"),
            ("characters/detective", "shared_lines/any_time"),
        ]
        self.assertEqual(expected, names)

    def test_no_pair_comes_back_while_another_reference_can_be_drawn(self):
        theme = seeded_theme(casebook.EVEN)
        picker = Picker(theme)
        picks = [picker.pick() for _ in range(6)]
        names = [tuple(option.name for option in pick) for pick in picks]

        expected = [
            ("characters/host", "scenes/dusk"),
            ("narrators/chorus", "scenes/noon"),
            ("characters/host", "scenes/dawn"),
            ("narrators/chorus", "scenes/dusk"),
            ("characters/host", "scenes/noon"),
            ("narrators/chorus", "scenes/dawn"),
        ]
        self.assertEqual(expected, names)


class TurnsTest(unittest.TestCase):
    def test_an_entry_that_had_its_turn_waits(self):
        theme = Theme(casebook.EVEN)
        dawn, noon, dusk = theme.references_outside("characters")
        turns = Turns()

        turns.take(dawn)

        self.assertEqual([noon, dusk], turns.next_up([dawn, noon, dusk]))

    def test_once_every_entry_had_a_turn_the_earlier_half_is_next_up(self):
        theme = Theme(casebook.EVEN)
        dawn, noon, dusk = theme.references_outside("characters")
        turns = Turns()

        turns.take(dawn)
        turns.take(noon)
        turns.take(dusk)

        self.assertEqual([dawn, noon], turns.next_up([dawn, noon, dusk]))

    def test_an_entry_taken_again_counts_its_latest_turn(self):
        theme = Theme(casebook.EVEN)
        dawn, noon, dusk = theme.references_outside("characters")
        turns = Turns()

        turns.take(dawn)
        turns.take(noon)
        turns.take(dusk)
        turns.take(dawn)

        self.assertEqual([noon, dusk], turns.next_up([dawn, noon, dusk]))

    def test_an_entry_weighing_0_never_holds_up_the_rest(self):
        theme = Theme(casebook.MOSTLY_WEIGHTLESS)
        dawn, noon, dusk = theme.perspectives
        turns = Turns()

        turns.take(dawn)

        self.assertEqual([dawn], turns.next_up([dawn, noon, dusk]))


class PickTextTest(unittest.TestCase):
    def test_a_pick_shows_its_perspective_and_then_its_reference(self):
        theme = seeded_theme(baker_street.OPTIONS)
        picker = Picker(theme)
        perspective, reference = picker.pick()
        rows = pick_text(perspective, reference).splitlines()

        expected = [
            "perspective: characters/detective",
            "reference: scenes/stakeout",
        ]
        self.assertEqual(expected, rows)


class ReportingFailuresTest(unittest.TestCase):
    def test_a_pick_where_every_option_weighs_0_fails_naming_why(self):
        theme = Theme(casebook.WEIGHTLESS)
        picker = Picker(theme)

        with self.assertRaises(SystemExit) as exited:
            with reporting_failures():
                picker.pick()

        why = "every option weighs 0"
        expected = f"Picker FAILED: MissingWeight: {why}"
        self.assertEqual(expected, exited.exception.code)
