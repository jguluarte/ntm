# The picker

The picker draws a theme's picks, each a perspective and a reference, from its
options file, and works out the numbers it draws by.
`references/theme-files.md`, at the plugin's root, describes that file. It needs
Python 3 with PyYAML and jsonschema.

```
python3 pick_list.py draw --options <file> --count <number> [--seed <number>]
python3 recalculate.py start --options <file> <entry file>...
python3 recalculate.py adjust --options <file> --history <file> --since <date>
python3 theme_size.py --options <file> --messages-a-week <number>
```

`draw` prints that many picks as a YAML list, in the order drawn, each item a
`perspective:` and a `reference:`. The same `--seed` draws the same picks. Each
entry, in either role, waits until every other one that could take its place has
had a turn; when all have, the half whose turns came earliest are next up. No
pair comes back while the perspective has another reference to draw.

`start` gives a new theme its first weights and speaker rate. `adjust` moves the
scores of each message's picks by its `verdict` and `feedback`, for the
history's lines sent on or after `--since`. Both print `saved: <file>`.

`theme_size.py` prints one line: how many perspectives and references the theme
can draw, against a floor of 2 and an aim of 4 of each for every message a week.
It starts `thin:` when either is under the floor, or else `fine:`.

A failure prints one `Picker FAILED:` or `Recalculation FAILED:` line on stderr
and exits 1.
