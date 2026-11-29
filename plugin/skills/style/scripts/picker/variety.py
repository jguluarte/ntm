import argparse
import sys
from dataclasses import dataclass

from picker import reporting_failures
from theme import Theme

LEAST_PER_MESSAGE = 2
AIMED_PER_MESSAGE = 4


@dataclass(frozen=True)
class Variety:
    perspectives: float
    references: float
    messages_a_week: int

    @classmethod
    def of(cls, theme, messages_a_week):
        perspective_chances = theme.perspective_lottery().chance_by_candidate
        reference_weights = {
            option: option.draw_weight for option in theme.references
        }
        return cls(
            cls._effective_count(perspective_chances.values()),
            cls._effective_count(reference_weights.values()),
            messages_a_week,
        )

    @property
    def least(self):
        return LEAST_PER_MESSAGE * self.messages_a_week

    @property
    def aimed(self):
        return AIMED_PER_MESSAGE * self.messages_a_week

    @property
    def is_thin(self):
        return min(self.perspectives, self.references) < self.least

    def text(self):
        counts = (
            f"about {round(self.perspectives)} perspectives and "
            f"{round(self.references)} references"
        )
        needs = (
            f"{self.messages_a_week} messages a week need {self.least} "
            f"of each, and do best with {self.aimed}"
        )
        verdict = "thin" if self.is_thin else "ok"
        return f"{verdict}: {counts}; {needs}"

    @staticmethod
    def _effective_count(weights):
        weights = list(weights)
        total = sum(weights)

        if not total:
            return 0.0

        return 1 / sum((weight / total) ** 2 for weight in weights)


def parser():
    command_line = argparse.ArgumentParser(exit_on_error=False)
    subcommands = command_line.add_subparsers(required=True)
    subcommand = subcommands.add_parser("check", exit_on_error=False)
    subcommand.add_argument("--options", required=True)
    subcommand.add_argument("--messages-a-week", type=int, required=True)
    return command_line


if __name__ == "__main__":
    with reporting_failures():
        flags = parser().parse_args(sys.argv[1:])
        theme = Theme(flags.options)
        print(Variety.of(theme, flags.messages_a_week).text())
