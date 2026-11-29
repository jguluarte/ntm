# The picker

The picker draws a theme's picks, each a perspective and a reference, from its
options file, and works out the numbers it draws by.
`references/theme-files.md`, at the plugin's root, describes that file. It needs
Python 3 with PyYAML and jsonschema.

```
python3 pick_list.py draw --options <file> --count <number> [--seed <number>]
python3 recalculate.py start --options <file> <entry file>...
python3 recalculate.py adjust --options <file> --history <file> --since <date>
python3 variety.py check --options <file> --messages-a-week <number>
```

`draw` prints that many picks as a YAML list, in the order drawn, each item a
`perspective:` and a `reference:`. The same `--seed` draws the same picks. Each
entry drawn for a role rests for as many draws of that role as half the entries
it has, unless nothing else can be drawn.

`start` gives a new theme its first weights and speaker rate. `adjust` moves the
scores of each message's picks by its `verdict` and `feedback`, for the
history's lines sent on or after `--since`. Both print `saved: <file>`.

`check` prints one line: `ok:` or `thin:`, with how many perspectives and
references the theme draws from, counted as equally likely entries, and the 2
and 4 of each per message a week it needs and aims for.

A failure prints one `Picker FAILED:` or `Recalculation FAILED:` line on stderr
and exits 1.
