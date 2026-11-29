# Building the theme

Build the theme with the user one stage at a time, from what they picked. Each
section below is a stage: what to ask them, and what it writes in the theme's
files. For a theme they already have, sort it into these files, then build
what's missing with them and grow it to its size, as Growing a theme says.

`${CLAUDE_PLUGIN_ROOT}/references/theme-files.md` gives each file's shape.

A theme should be something with enough breadth and material to pull from that
it can create sufficient variation, so it won't become repetitive. A show is a
good option, as you can pull from its entire canon. While you could use a single
character, it will take more effort to ensure an adequate dataset to avoid
repetition. Build every part with several options to draw from, so reminders
keep changing. Tell them when the world they picked is too small to fill a theme
of its size.

## Its size

A theme is sized to how many messages it sends: Messages a week, in the Themes
part of `%Settings`. When it's empty, count it from their jobs, each reminder on
each day it runs plus the weekly message, such as 22 for three reminders every
day; save it there.

Each message draws one perspective and one reference, and the picker rests an
entry until every other one has had a turn. Aim for 4 of each for every message
a week, which brings an entry back about once a month: 88 of each for 22
messages a week. Fewer than 2 of each is thin: entries come back within a
fortnight, and sooner as the theme learns what works. A scene can count as both.
The variety check, in the skill's step 3, counts them as the picker draws them,
weights and scores included.

Each speaker carries at least 6 lines or riffs, since a speaker comes back more
often than any other entry.

## The world

Their world, where they sit in it, and who talks to them. Then what makes them
open a reminder: a joke, a jab, a running bit, a story that picks up where
yesterday left off. Several can combine.

Ask how their day maps onto the world, if it does at all: the weekly plan, and
the morning, afternoon and evening reminders. The intro's example is one way;
it's theirs to decide. Ask too whether there is anything they don't want in it.

Agree the theme's name with them, since it names each of the theme's files, and
write it as the root's `theme`. Write the rest in its `world`: the world and
where they sit in it, what hooks them, how their day maps onto it, what stays
out, and who tells the story when no one in particular speaks.

Write any of the world's words a writer would otherwise get wrong in the
terminology file.

## The levels

The different ways the theme talks to them: an everyday one, how it snaps back
when a task keeps getting put off, and how it celebrates when it's earned.
Shame, a cheerleader, a demon that stalks them, jabs that sharpen each time:
whatever gets them moving. Talk through with them what they want, then decide
what fits their theme. Ask how hard each level goes: swearing, roasting and
mockery are all welcome when they want them. Push for vivid.

Write the levels in the root's `escalation` and `finishing_tasks`. The user
decides how many each has. Set entries aside for a `finishing_tasks` level only
when it's rare, a win or a big win: the writer reads them for every message at
that level, so one or two entries for finished tasks colour every one of them.
Put entries for finished tasks in the main pools instead. Most themes start from
these:

| Level | `escalation`             | `finishing_tasks`             |
| ----- | ------------------------ | ----------------------------- |
| 1st   | No task has slipped      | A finished task               |
| 2nd   | A task has slipped once  | A win                         |
| 3rd   | A task has slipped twice | A big win: a project finished |
| 4th   | A task has kept slipping |                               |

## The kinds

Derive the theme's kinds from the world's own material, as the user describes it
and as you know it. Propose kinds, each with an `about` saying what an entry is
and how a message uses one, and the keys its entries share. The user keeps,
renames or drops them.

Give every kind that isn't a speaker the keys that let one entry carry many
messages: what it is, how it plays out in the world, and how to set a task in
it, such as a scene's staging or a moment's callback. A name and one sentence
gives the writer nothing to vary across its versions. The picks keep a theme's
beats changing over time, whatever the day holds: a pick is taken by whichever
message comes next, a morning with nothing done or an evening after a win. Write
each entry so any message can use it.

The writer never sees earlier messages, so an entry can't carry a story it makes
up from one message to the next, such as an island of the week with its own
villain: the tasks carry what continues. Make each entry stand on its own.

Write each entry file, a pool for each kind in the options file, with its
`roles`, and the root's `files`.

## The entries

Ask the user how they want to see their theme's entries, and save their answer
as Theme entries, in the Themes part of `%Settings`. When it's already there,
use it without asking again. Size counts in this choice: a theme of its size
runs to well over a hundred entries.

| Theme entries   | How the entries get written                                                            |
| --------------- | -------------------------------------------------------------------------------------- |
| With me         | Each entry with them: they say it, or say yes to one you offer                         |
| A few at a time | You offer a batch of each kind, and they say yes or no to each one                     |
| Surprise me     | You write every entry from the world's canon, unseen; their choice is their yes to all |

For Surprise me, show them only the counts as you go, never an entry. Its yes
covers what this run or a later one writes in the theme, including growing it.

Every quote in `lines`, and every `line` of a riff, is true to their world: the
user says it, or confirms one you offer, or, for Surprise me, you are sure it's
said in the canon, word for word. Anything you aren't sure of becomes a riff's
`bend`, or stays out.

Write entries until the theme reaches its aim. Favour ones that can be used many
ways. Add each entry to its entry file and to its kind's pool in the options
file, and save each kind's file as it fills, so a later chat picks up where this
one stopped. For Surprise me, each kind can be written by a subagent of its own,
handed the root, this guide and how many entries it adds, so the kinds fill at
once.

When they want to stop short of the aim, it's their call. When the theme is
still thin, tell them in a line how thin, from the variety check.

## Growing a theme

To grow a theme they already have, read its files, then add entries to it as The
entries says, in their Theme entries, up to its aim. Keep every entry, by its
slug, with its weight and score: never drop or rename one. Deepen any entry that
lacks the keys The kinds asks for, and give a frequent `finishing_tasks` level
that has entries set aside more of them, as The levels says. New kinds are
welcome when the world has material the theme doesn't use yet.
