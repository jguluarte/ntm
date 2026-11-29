import unittest

from fixtures import baker_street, casebook, repertory
from picker import Picker, Resting, pick_text, reporting_failures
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


class RestingTest(unittest.TestCase):
    def test_an_entry_drawn_lately_rests(self):
        theme = Theme(repertory.OPTIONS)
        resting = Resting(["scenes/fog", "characters/doctor"])

        names = resting.among(theme.perspectives)

        self.assertEqual({"scenes/fog", "characters/doctor"}, names)

    def test_an_entry_outside_the_candidates_is_left_out(self):
        theme = Theme(repertory.OPTIONS)
        resting = Resting(["clues/pipe", "scenes/fog"])

        names = resting.among(theme.perspectives)

        self.assertEqual({"scenes/fog"}, names)

    def test_the_longest_rested_half_wakes_when_every_candidate_rests(self):
        theme = Theme(repertory.OPTIONS)
        scenes = ["stakeout", "drawing_room", "fog", "train"]
        resting = Resting(f"scenes/{slug}" for slug in scenes)

        names = resting.among(theme.references_outside("clues"))

        self.assertEqual({"scenes/fog", "scenes/train"}, names)

    def test_an_entry_drawn_again_rests_as_the_latest(self):
        theme = Theme(repertory.OPTIONS)
        scenes = ["stakeout", "drawing_room", "fog", "train", "stakeout"]
        resting = Resting(f"scenes/{slug}" for slug in scenes)

        names = resting.among(theme.references_outside("clues"))

        self.assertEqual({"scenes/train", "scenes/stakeout"}, names)


class NoRepeatTest(unittest.TestCase):
    PERSPECTIVES = 8

    def test_no_entry_comes_back_while_others_can_be_drawn(self):
        picker = Picker(seeded_theme(repertory.OPTIONS))
        picks = [picker.pick() for _ in range(self.PERSPECTIVES // 2)]
        names = [option.name for pick in picks for option in pick]

        self.assertEqual(len(names), len(set(names)), names)

    def test_a_forced_repeat_never_comes_straight_back(self):
        picker = Picker(seeded_theme(repertory.OPTIONS))
        picks = [picker.pick() for _ in range(RUNS * 5)]
        names = [perspective.name for perspective, _ in picks]

        for earlier, later in zip(names, names[1:]):
            self.assertNotEqual(earlier, later)

    def test_entries_sent_lately_sit_out_the_first_picks(self):
        sent_lately = [("characters/detective", "clues/pipe")]
        picker = Picker(seeded_theme(repertory.OPTIONS), sent_lately)
        picks = [picker.pick() for _ in range(3)]
        names = {option.name for pick in picks for option in pick}

        self.assertFalse(names & {"characters/detective", "clues/pipe"})

    def test_a_pair_comes_back_only_when_every_pair_is_drawn(self):
        picker = Picker(seeded_theme(casebook.EVEN))
        every_pair = 2 * 3

        picks = [picker.pick() for _ in range(every_pair)]

        self.assertEqual(every_pair, len(set(picks)))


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
