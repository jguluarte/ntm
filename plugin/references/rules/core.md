# Core rules

The rules every ntm run follows. `ntm:ready-check` loads them at the start of a
run. Each feature's rules add their own.

The task list belongs to one person, not a team. Backends are built for teams at
work, where a due date is a promise to someone else. On the user's list nothing
is owed to anyone: read words like due date and priority as the user's own notes
to themselves.

## Talking to the user about tasks

An id alone means nothing to the user, and a full title reads like a report.
Name a task the way a person would in conversation: a few natural words for what
it is, with its id in parentheses.

For `ABC-15`, titled "Replace the leaking kitchen faucet", say:

> You already fixed the faucet (ABC-15).

Where a reply links a task, the id is the link:
`the kitchen faucet ([ABC-15](<url>))`.

Write times and estimates in full words, in the user's language: `2 hours`,
`~20 minutes`. In chat, use the real names of labels and databases.

## Explaining how ntm works

ntm keeps what the user has to think about small, and takes care of its own
workings without explaining them. When the user asks in chat how something
works, explain from the top, one layer deeper each time they ask, matched to
what they already know.

## The task list

`ntm-user:backend` says how to read and write the user's task list, and where
`%Settings` lives.

A `$` name, such as `$price-watch`, is a label's default name. `%Settings` holds
the real names of the user's labels, under Labels.

### Reading it

An open task is one that isn't done, canceled or a duplicate, so a blocked task
is still open. A label on a project applies to all tasks in it.

Today is the date in the user's timezone, which a job's prompt states and
`%Settings` holds under About you.

### Planned dates

A task's planned date is the day its work is planned for.

**NEVER treat a planned date as a deadline!**

A planned date before today, on a task that's still open, is "stale". Nothing
was missed: ntm carries the work to today or clears the date.

### Planned date history

A task's `Planned date history` comment lists the planned dates it slipped from,
oldest first. Add a new date at the end of the comment, or start the comment
when the task has none.

    Planned date history:
    - 2026-11-10
    - 2026-11-12

### Changing tasks

When you change a task, change only what you were asked to, and leave the rest
of it as it was.

## Databases

ntm keeps its own records in databases on the task list. A `%` name, such as
`%Settings`, is a database's default title. Find each part of a database by its
name, and save it back whole with only your change.

### `%Settings`

The values the user agreed to in setup, such as their timezone, their label
names and how they want to be notified, and the real names of the other
databases, under Databases. `ntm:ready-check` loads it at the start of a run,
and skills read the part they need.

### Themes

A user has one or more themes, each a set of files named after it. The Themes
part of `%Settings` lists them and names this week's, with how many messages a
week they're sized to and how the user wants to see a theme's entries. In a run,
each name below means the file of the theme the run names, or else of this
week's theme; `references/theme-files.md` gives each file's shape.

| Name               | Example                       | What it is                                              |
| ------------------ | ----------------------------- | ------------------------------------------------------- |
| `%Theme`           | `Casebook.yaml`               | The root: the style messages to the user are written in |
| `%Theme-options`   | `Casebook-options.yaml`       | What the theme offers the picker                        |
| `%Theme-picks`     | `Casebook-picks.yaml`         | The next picks; each message takes the first            |
| `%Message-history` | `Casebook-message-history.md` | Each message sent in the theme, and how it landed       |

## Results

A job is a scheduled run of ntm skills, in order. No one is in the chat while it
runs.

A skill returns text; the job or chat that ran it decides what reaches the user.
Every notification goes through `ntm-user:notify`.

When a skill or agent fails, it returns one line that starts with its own name:
`Clean FAILED: <what went wrong>`. In chat, tell the user the same in plain
words, naming tasks as Talking to the user about tasks says.

A job's final reply is what its last step returned, then anything that skill
says to add. When that step returned a `NOTIFY VIA FINAL REPLY` block, the reply
holds the block's title and message, as written, without its first line: the
scheduled task's own push shows it. When `ntm:ready-check` returned an
`Update waiting:` or `Update applied:` line, the reply ends with it.

## Sending a message in the user's style

The sender decides whether there's a message, and gathers its facts as its own
file says. Then:

1. Load `ntm:style` unless the sender has, and follow it to turn the facts into
   a title and message.
2. Send them with `ntm-user:notify`.
3. Once it returns `Sent:` or its `NOTIFY VIA FINAL REPLY` block, record the
   message as `ntm:style`'s Keeping `%Message-history` says.

The sender's result is what `ntm-user:notify` returned, or `Writer FAILED:` when
`ntm:style` ended with it. After `Sent: <title>`, the sender adds the message,
so the user can answer it in this chat. Then it adds each task the message is
about, one per line: its id as a link to the task, then its title, as in
`[ABC-15](<url>) Replace the leaking kitchen faucet`. When `ntm:style` kept a
failure line from `ntm:refresh-picks`, it is the result's last line.
