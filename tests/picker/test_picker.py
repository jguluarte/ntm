import tempfile
import unittest
from pathlib import Path

from fixtures import baker_street, casebook, witness_statements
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

    def test_no_entry_or_pair_repeats_while_another_can_take_its_place(self):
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

    def test_a_perspective_paired_with_all_it_can_draw_repeats_a_pair(self):
        folder = self.enterContext(tempfile.TemporaryDirectory())
        options = Path(folder) / "Even-options.yaml"
        even = Theme(casebook.EVEN)
        even.set_weight("scenes/dusk", 0)
        even.save(options)
        theme = seeded_theme(options)
        picker = Picker(theme)
        picks = [picker.pick() for _ in range(5)]
        names = [tuple(option.name for option in pick) for pick in picks]

        expected = [
            ("characters/host", "scenes/noon"),
            ("narrators/chorus", "scenes/dawn"),
            ("characters/host", "scenes/dawn"),
            ("narrators/chorus", "scenes/noon"),
            ("characters/host", "scenes/dawn"),
        ]
        self.assertEqual(expected, names)


class TurnsTest(unittest.TestCase):
    def test_an_entry_that_had_its_turn_waits(self):
        theme = Theme(witness_statements.OPTIONS)
        one_line, three_lines, nine_lines, no_lines = theme.perspectives
        turns = Turns()

        turns.take(one_line)

        expected = [three_lines, nine_lines, no_lines]
        self.assertEqual(expected, turns.next_up(theme.perspectives))

    def test_once_every_entry_had_a_turn_the_earlier_half_is_next_up(self):
        theme = Theme(witness_statements.OPTIONS)
        one_line, three_lines, nine_lines, no_lines = theme.perspectives
        turns = Turns()

        turns.take(one_line)
        turns.take(three_lines)
        turns.take(nine_lines)
        turns.take(no_lines)

        expected = [one_line, three_lines]
        self.assertEqual(expected, turns.next_up(theme.perspectives))

    def test_an_entry_taken_again_counts_its_latest_turn(self):
        theme = Theme(witness_statements.OPTIONS)
        one_line, three_lines, nine_lines, no_lines = theme.perspectives
        turns = Turns()

        turns.take(one_line)
        turns.take(three_lines)
        turns.take(nine_lines)
        turns.take(no_lines)
        turns.take(one_line)

        expected = [three_lines, nine_lines]
        self.assertEqual(expected, turns.next_up(theme.perspectives))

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
