---
name: refresh-picks
user-invocable: false
description: >-
    Keeps your reminders changing week to week. It chooses, from your theme, who
    or what tells each one and what it draws on, and chooses again when those
    run out or you build a new theme. Your weekly setup runs it for you. It
    draws 25 picks from a theme's `%Theme-options` into `%Theme-picks`, which
    each message takes its pick from; for the weekly setup job, it first runs
    ntm:recalculate-theme-scores. Also run by ntm:style when the picks run out,
    and by ntm:theme-builder for the theme it built.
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

### 2. Hand over the message history

Write the text of the `jsonl` block of this theme's `%Message-history` to a file
named for its database, such as `Casebook-message-history.jsonl`, in the same
folder, exactly as read. The draw rests what the user saw in the last week, so
the new picks don't bring it straight back. With no history, leave `--history`
and `--since` out of the draw.

### 3. Draw the week's picks

With `--since` the date seven days before today:

```
python3 ${CLAUDE_PLUGIN_ROOT}/skills/style/scripts/picker/pick_list.py draw \
    --options <the file> --count 25 \
    --history <the history file> --since <date>
```

No entry comes back in the list until every other one that could take its place
has had a turn, and no two entries are paired twice while another pairing is
left.

It prints the picks as a YAML list, in the order drawn:

```
- perspective: characters/detective
  reference: scenes/stakeout
- perspective: scenes/stakeout
  reference: shared_lines/any_time
```

### 4. Save

Save what the draw printed as the `yaml` block of this theme's `%Theme-picks`,
replacing the list there, or creating `%Theme-picks` when there is none.

### 5. Check the theme's variety

With Messages a week from the Themes part of `%Settings`, run:

```
python3 ${CLAUDE_PLUGIN_ROOT}/skills/style/scripts/picker/variety.py check \
    --options <the file> --messages-a-week <messages a week>
```

It prints one line, starting `ok:` or `thin:`. When Messages a week is empty,
skip this step. Its failure doesn't fail the refresh: the picks are saved.

## Result

For a job, return `Refreshed <Theme>-picks.yaml: 25 picks`, and on a `thin:`
line, `Thin theme: <Theme>: <the rest of the line>`. For the weekly setup job,
the lines of `ntm:recalculate-theme-scores` come first.

In chat, on a `thin:` line, tell the user in plain words how many the theme
draws from and needs, and offer to grow it with `ntm:theme-builder`.

Any output from the draw other than the picks, or a Refresh step you can't do,
means it failed: save no picks, and end with the `Picker FAILED:` line it
printed, or else `Refresh-picks FAILED: <why>`. In chat, tell the user the same
in plain words.
