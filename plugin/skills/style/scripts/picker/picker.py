import contextlib
import sys
from collections import deque


class Picker:
    """Draws picks, resting each entry for a while after it is drawn.

    An entry drawn as the perspective sits out the next draws of
    perspectives, and one drawn as the reference sits out the next draws of
    references: as many draws as half the entries that role can draw from.
    So in a theme with twice as many entries as messages a week, no entry
    is drawn twice for the same role within a week of messages.
    """

    def __init__(self, theme):
        self.theme = theme
        self._resting_perspectives = self._rest_for(theme.perspectives)
        self._resting_references = self._rest_for(theme.references)

    def pick(self):
        perspective = self.theme.draw_perspective(
            frozenset(self._resting_perspectives),
        )
        reference = self.theme.draw_reference_outside(
            perspective.kind, frozenset(self._resting_references),
        )
        self._resting_perspectives.append(perspective.name)
        self._resting_references.append(reference.name)
        return perspective, reference

    @staticmethod
    def _rest_for(options):
        drawable = [option for option in options if option.draw_weight]
        return deque(maxlen=len(drawable) // 2)


def pick_text(perspective, reference):
    return f"perspective: {perspective.name}\nreference: {reference.name}"


@contextlib.contextmanager
def reporting_failures():
    try:
        yield
    except Exception as failure:
        why = " ".join(str(failure).split())
        sys.exit(f"Picker FAILED: { type(failure).__name__ }: {why}")
