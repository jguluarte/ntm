---
name: refresh-picks
user-invocable: false
description: >-
    Keeps your reminders changing week to week. It chooses, from your theme, who
    or what tells each one and what it draws on, and chooses again when those
    run out or you build a new theme. It also checks your theme's size: when it
    has too few entries for the messages you get, it adds a few each week if you
    chose Surprise me, or else your weekly setup tells you how to grow it. Your
    weekly setup runs it for you. It draws 25 picks from a theme's
    `%Theme-options` into `%Theme-picks`, which each message takes its pick
    from; for the weekly setup job, it first runs ntm:recalculate-theme-scores.
    Also run by ntm:style when the picks run out, and by ntm:theme-builder for
    the theme it built.
---

# ntm:refresh-picks

## Usage

```
/ntm:refresh-picks
```

## Setup

Run `/ntm:ready-check`, unless it already ran in this session. The theme is the
one the run names, or else this week's theme, as `%Settings` names it.

For the weekly setup job, load `ntm:recalculate-theme-scores` and follow it
first, for last week's theme. Keep its lines for the result, and go on even when
it fails.

Then read this theme's `%Theme-options`, such as `Casebook-options.yaml`. When
there is none, the theme isn't built for the picker: end the run with
`Nothing to refresh: no <Theme>-options.yaml`.

## Refresh

### 1. Hand over the options file

When `ntm:recalculate-theme-scores` saved this theme's `%Theme-options`, its
file is already in the working folder. Otherwise, write the text of its `yaml`
block to a file named for its database, such as `Casebook-options.yaml`, in this
session's working folder, exactly as read, never from memory.

### 2. Draw the week's picks

```
python3 ${CLAUDE_PLUGIN_ROOT}/skills/style/scripts/picker/pick_list.py draw \
    --options <the file> --count 25
```

No entry comes back until the others that could take its place have had a turn,
and no pair repeats while the perspective has another reference to draw. It
prints the picks as a YAML list, in the order drawn:

```
- perspective: scenes/stakeout
  reference: shared_lines/any_time
- perspective: characters/detective
  reference: scenes/stakeout
```

### 3. Save

Save what the draw printed as the `yaml` block of this theme's `%Theme-picks`,
replacing the list there, or creating `%Theme-picks` when there is none.

### 4. Check the theme's size

The theme's size is how many entries it can draw as perspectives and as
references. Check it against Messages a week, in the Themes part of `%Settings`:

```
python3 ${CLAUDE_PLUGIN_ROOT}/skills/style/scripts/picker/theme_size.py \
    --options <the file> --messages-a-week <messages a week>
```

It prints one line, such as:

```
thin: 30 perspectives and 41 references; the floor is 44 of each and the aim 88
```

A theme under the floor is thin: its reminders repeat within a fortnight.
Whatever this step or the next prints, the picks stay saved. For the weekly
setup job, a thin theme is one more fact for the week's message: it has too few
entries for the messages they get, so its reminders repeat; or, when step 5 grew
it, it gained entries, so they repeat less.

### 5. Grow a thin theme

For the weekly setup job, when the check printed `thin:`, Theme entries, in the
Themes part of `%Settings`, says what happens.

With Surprise me, the user's yes covers new entries: write 6 of them yourself,
from what you know of the theme's world. Read the theme's root, and The entries
in the theme guide,
`${CLAUDE_PLUGIN_ROOT}/skills/theme-builder/references/theme.md`. Write each
entry as it says, in a kind that draws what the check found under the floor (a
speaker is a perspective), under a slug its pool doesn't list. Read the entry
file of each kind you write in, for its shape. Write its text, exactly as read,
to a file named for its database in the working folder, and add the entries to
it. Add each slug to its pool in the options file. Then work out the theme's
weights again:

```
python3 ${CLAUDE_PLUGIN_ROOT}/skills/style/scripts/picker/recalculate.py start \
    --options <the file> <each entry file you added to>
```

It prints `saved: <the options file>`. Save the text of each entry file you
added to, and of the options file as the script wrote it, as the `yaml` block of
its database. Anything else it prints, or a part of this you can't do, means the
theme didn't grow: save none of it, and keep the `Recalculation FAILED:` line or
`Refresh-picks FAILED: <why>` for the result.

With any other choice, write nothing, and add a line to the job's final reply
saying in plain words that `/ntm:theme-builder` can grow the theme.

## Result

For a job, return `Refreshed <Theme>-picks.yaml: 25 picks`, then
`<Theme> size: ` and the line the size check printed, then, when step 5 grew the
theme, `Grew <Theme>: 6 entries`, or its failure line. For the weekly setup job,
the lines of `ntm:recalculate-theme-scores` come first. In chat, tell the user
the theme's size in plain words, and when it's thin, that `/ntm:theme-builder`
can grow it.

Any output from the draw other than the picks, or a step you can't do before the
picks are saved, means it failed: save no picks, and end with the
`Picker FAILED:` line it printed, or else `Refresh-picks FAILED: <why>`. In
chat, tell the user the same in plain words.
