import argparse
import sys
from datetime import date

from message_history import MessageHistory
from picker import Picker, pick_text, reporting_failures
from theme import Theme


def parser():
    command_line = argparse.ArgumentParser(exit_on_error=False)
    subcommands = command_line.add_subparsers(required=True)
    subcommand = subcommands.add_parser("draw", exit_on_error=False)
    subcommand.add_argument("--options", required=True)
    subcommand.add_argument("--count", type=int, required=True)
    subcommand.add_argument("--seed", type=int)
    subcommand.add_argument("--history")
    subcommand.add_argument("--since", type=date.fromisoformat)
    return command_line


def picks_of(messages):
    return [message.picks for message in messages if len(message.picks) == 2]


def pick_list_text(picks):
    return "\n".join(_list_item(pick) for pick in picks)


def _list_item(pick):
    perspective_row, reference_row = pick_text(*pick).splitlines()
    return f"- {perspective_row}\n  {reference_row}"


if __name__ == "__main__":
    with reporting_failures():
        flags = parser().parse_args(sys.argv[1:])
        theme = Theme(flags.options, flags.seed)
        history = MessageHistory(flags.history) if flags.history else None
        sent_lately = history.sent_since(flags.since) if history else []
        picker = Picker(theme, picks_of(sent_lately))

        picks = [picker.pick() for _ in range(flags.count)]
        print(pick_list_text(picks))
