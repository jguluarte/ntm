import argparse
import sys

from picker import reporting_failures
from theme import Theme


def parser():
    command_line = argparse.ArgumentParser(exit_on_error=False)
    command_line.add_argument("--options", required=True)
    command_line.add_argument("--messages-a-week", type=int, required=True)
    return command_line


def size_text(theme, messages_a_week):
    perspectives = drawable_count(theme.perspectives)
    references = drawable_count(theme.references)
    # Below 2 per message, an entry comes back within a fortnight.
    floor = 2 * messages_a_week
    # At 4 per message, an entry comes back about once a month.
    aim = 4 * messages_a_week

    size = "thin" if min(perspectives, references) < floor else "fine"
    return (
        f"{size}: {perspectives} perspectives and {references} references; "
        f"the floor is {floor} of each and the aim {aim}"
    )


def drawable_count(options):
    return len([option for option in options if option.draw_weight])


if __name__ == "__main__":
    with reporting_failures():
        flags = parser().parse_args(sys.argv[1:])
        theme = Theme(flags.options)

        print(size_text(theme, flags.messages_a_week))
