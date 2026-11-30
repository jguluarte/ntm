# Building the theme

Build the theme with the user one stage at a time, from what they picked. Each
section below is a stage: what to ask them, and what it writes in the theme's
files. For a theme they already have, sort it into these files and build what's
missing with them.

`${CLAUDE_PLUGIN_ROOT}/references/theme-files.md` gives each file's shape.

A theme should be something with enough breadth and material to pull from that
it can create sufficient variation, so it won't become repetitive. A show is a
good option, as you can pull from its entire canon. While you could use a single
character, it will take more effort to ensure an adequate dataset to avoid
repetition. Build every part with several options to draw from, so reminders
keep changing. Tell them when their world is thin.

## The world

Their world, where they sit in it, and who talks to them. Then the kinds of
messages they want to see: a joke, a jab, a roast, a running bit, a cheer, a
moment played straight. Several can combine.

Ask how their day maps onto the world, if it does at all: the weekly plan, and
the morning, afternoon and evening reminders. The intro's example is one way;
it's theirs to decide. Ask too whether there is anything they don't want in it.

Agree the theme's name with them, since it names each of the theme's files, and
write it as the root's `theme`. Write the rest in its `world`: the world and
where they sit in it, the kinds of messages they want, how their day maps onto
it, what stays out, and who tells the story when no one in particular speaks.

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
decides how many each has. Most themes start from these:

| Level | `escalation`             | `finishing_tasks`             |
| ----- | ------------------------ | ----------------------------- |
| 1st   | No task has slipped      | A finished task               |
| 2nd   | A task has slipped once  | A win                         |
| 3rd   | A task has slipped twice | A big win: a project finished |
| 4th   | A task has kept slipping |                               |

Set entries aside for a `finishing_tasks` level only when it's rare, such as a
win or a big win, since the writer reads them for every message at that level.
Entries for a finished task, which is everyday, go in the pools.

## The kinds

Derive the theme's kinds from the world's own material, as the user describes it
and as you know it. Propose kinds, each with an `about` saying what an entry is
and how a message uses one, and the keys its entries share. The user keeps,
renames or drops them.

Most worlds have moments: single things that happened, once. Propose a moments
kind, drawn as a reference, with one entry per moment.

Choose keys that hold enough to write from many times, a different way each
time:

| Entry     | What its keys hold                                                          |
| --------- | --------------------------------------------------------------------------- |
| A speaker | How they sound, and at least 5 lines or riffs                               |
| A moment  | What happened, and its callback (a line that nods to it)                    |
| Any other | What it is, how it plays out in the world, and how to turn it toward a task |

Mark an entry `sincere: true` only when the user asked for moments played
straight.

Write each entry file, a pool for each kind in the options file, with its
`roles`, and the root's `files`.

## The entries

When Theme entries, in the Themes part of `%Settings`, is empty, ask the user
how involved they want to be with their theme's entries, and save their answer
there:

| Theme entries   | How an entry gets its yes                                 |
| --------------- | --------------------------------------------------------- |
| With me         | You and the user write it together                        |
| A few at a time | You offer a few at a time, and they say yes or no to each |
| Surprise me     | One yes up front, and the agent does the rest             |

When they choose Surprise me, ask for its yes in words a simple yes answers:
you'll write entries true to their world and keep them all a surprise.

A theme is sized to the user's Messages a week, in the Themes part of
`%Settings`:

|         | Perspectives        | References          |
| ------- | ------------------- | ------------------- |
| Minimum | 2 × Messages a week | 2 × Messages a week |
| Aim     | 4 × Messages a week | 4 × Messages a week |

Setup's default is 16 messages a week, so the minimum is 32 perspectives and 32
references, and the aim is 64 of each. At the aim, an entry comes back about
once a month.

Research their world broadly before you write: its whole cast, its places, its
arcs and its moments. Search the web when you can. Write from across all of it.

A pick goes to whichever message comes next, a morning with nothing done or an
evening after a win. Write each entry so any message can use it. Each entry
stands alone: the writer never sees earlier messages, so a story can't continue
from one message to the next.

Every line an entry quotes is one their world really has: one the user gives,
one you know, or one research found.

Add each entry to its entry file and to its kind's pool in the options file.

## Growing a theme

To grow one of their themes, check its size as steps 1 and 4 of
`ntm:refresh-picks` say, and read the entries it has so you know what's there.
Then write entries as The entries says, from across their world rather than
variations of what it has, until its perspectives and its references both reach
the aim the check printed, or the user says stop. Keep every entry it already
has.
