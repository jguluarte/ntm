import contextlib
import sys


class Resting:
    """The entries drawn lately, which sit out while others can be drawn.

    An entry rests from the moment it's drawn, whichever role it was drawn
    for, so none comes back until every other entry that could take its
    place has had a turn. When every candidate is resting, a repeat can't
    be helped: the half that has rested longest wakes, so the repeat is
    never one of the latest.
    """

    def __init__(self, entry_names=()):
        self._names = []

        for name in entry_names:
            self.add(name)

    def add(self, entry_name):
        if entry_name in self._names:
            self._names.remove(entry_name)

        self._names.append(entry_name)

    def among(self, options):
        drawable = {option.name for option in options if option.draw_weight}
        resting = [name for name in self._names if name in drawable]

        if len(resting) == len(drawable):
            longest_rested = (len(resting) + 1) // 2
            resting = resting[longest_rested:]

        return frozenset(resting)


class Picker:
    """Draws picks, none of which repeats while another can be drawn.

    `sent_lately` holds the picks the user has just seen, oldest first, each
    a perspective's name and a reference's name. Their entries rest from the
    first draw, and no new pick pairs the same two again.
    """

    def __init__(self, theme, sent_lately=()):
        self.theme = theme
        self._pairs = set(sent_lately)
        self._resting = Resting(name for pair in sent_lately for name in pair)

    def pick(self):
        perspective = self.theme.draw_perspective(
            self._resting.among(self.theme.perspectives),
        )
        self._resting.add(perspective.name)

        reference = self.theme.draw_reference_outside(
            perspective.kind, self._references_resting_for(perspective),
        )
        self._resting.add(reference.name)
        self._pairs.add((perspective.name, reference.name))
        return perspective, reference

    def _references_resting_for(self, perspective):
        references = self.theme.references_outside(perspective.kind)
        resting = self._resting.among(references)
        paired = {
            reference.name for reference in references
            if (perspective.name, reference.name) in self._pairs
        }
        unpaired_left = any(
            reference.draw_weight for reference in references
            if reference.name not in resting | paired
        )
        return resting | paired if unpaired_left else resting


def pick_text(perspective, reference):
    return f"perspective: {perspective.name}\nreference: {reference.name}"


@contextlib.contextmanager
def reporting_failures():
    try:
        yield
    except Exception as failure:
        why = " ".join(str(failure).split())
        sys.exit(f"Picker FAILED: { type(failure).__name__ }: {why}")
