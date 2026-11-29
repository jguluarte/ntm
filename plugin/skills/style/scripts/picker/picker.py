import contextlib
import math
import sys


class Turns:
    def __init__(self):
        self._taken = []

    def take(self, option):
        if option in self._taken:
            self._taken.remove(option)

        self._taken.append(option)

    def next_up(self, options):
        drawable = [option for option in options if option.draw_weight]
        waiting = [option for option in drawable if option not in self._taken]

        if waiting:
            return waiting

        taken = [option for option in self._taken if option in drawable]
        half = math.ceil(len(taken) / 2)
        return taken[:half]


class Picker:
    def __init__(self, theme):
        self.theme = theme
        self._turns = Turns()
        self._pairs = set()

    def pick(self):
        perspectives = self._turns.next_up(self.theme.perspectives)
        perspective = self.theme.draw_perspective(perspectives)
        self._turns.take(perspective)

        references = self._turns.next_up(self._references_for(perspective))
        reference = self.theme.draw_reference(references)
        self._turns.take(reference)

        self._pairs.add((perspective, reference))
        return perspective, reference

    def _references_for(self, perspective):
        references = self.theme.references_outside(perspective.kind)
        unpaired = [
            reference for reference in references
            if reference.draw_weight
            and (perspective, reference) not in self._pairs
        ]
        return unpaired or references


def pick_text(perspective, reference):
    return f"perspective: {perspective.name}\nreference: {reference.name}"


@contextlib.contextmanager
def reporting_failures():
    try:
        yield
    except Exception as failure:
        why = " ".join(str(failure).split())
        sys.exit(f"Picker FAILED: { type(failure).__name__ }: {why}")
