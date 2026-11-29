# The picker

The picker draws a theme's picks, each a perspective and a reference, from its
options file, and works out the numbers it draws by.
`references/theme-files.md`, at the plugin's root, describes that file. It needs
Python 3 with PyYAML and jsonschema.

```
python3 pick_list.py draw --options <file> --count <number> [--seed <number>]
    [--history <file> --since <date>]
python3 recalculate.py start --options <file> <entry file>...
python3 recalculate.py adjust --options <file> --history <file> --since <date>
python3 variety.py check --options <file> --messages-a-week <number>
```

`draw` prints that many picks as a YAML list, in the order drawn, each item a
`perspective:` and a `reference:`. The same `--seed` draws the same picks. An
entry that was drawn rests, whichever role it was drawn for, until every other
entry that could take its place has had a turn. When all of them rest, the half
that has rested longest wakes. With `--history`, a theme's message history as
JSON lines, the entries of messages sent on or after `--since` rest from the
first pick.

`start` gives a new theme its first weights and speaker rate. `adjust` moves the
scores of each message's picks by its `verdict` and `feedback`, for the
history's lines sent on or after `--since`. Both print `saved: <file>`.

`check` counts each role's entries as the number of equally likely ones that
would repeat as often, 1 over the sum of each entry's squared chance of being
drawn, so weights, scores and the speaker rate all move it. It prints one line:
`ok:` or `thin:`, with how many perspectives and references the theme draws
from, counted as equally likely entries, and the 2 and 4 of each per message a
week it needs and aims for.

A failure prints one `Picker FAILED:` or `Recalculation FAILED:` line on stderr
and exits 1.
