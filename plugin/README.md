# Neurodivergent Task Manager (ntm)

## Getting started

Ntm comes as two plugins. `ntm` is the one you install. `ntm-user` is a plugin
of your own: setup builds it from your answers, and you install it too.

1. Run `/ntm:setup`. It connects your task list, sets up the features and theme
   you pick, and builds your plugin.
2. Install the plugin setup built for you.
3. In a new chat, say "run the ntm self-test" to try everything out.
4. Go back to setup's chat and tell it the test passed. Setup then schedules
   your jobs.

These are different components of ntm that work in concert to make your AI act
like an actual assistant.

## Core skills

These are the shared pieces the rest of ntm is built on. You run setup once,
when you start; the others are there whenever you or ntm need them.

### `/ntm:help`

Shows you ntm's guide in the chat, any time you want to know what ntm does or
what one of its skills is for.

### `/ntm:setup`

This acts as a setup wizard to make sure you have everything needed to run ntm.
It builds a plugin of your own for you to install, and schedules your jobs once
the self-test passes.

### `/ntm:update`

Run it after you install a new version of ntm. It tells you what's new since
your last update, helps you set up anything the new version offers, and rebuilds
your own plugin when needed. When a new version needs nothing from you, ntm
brings your setup up to it on its own.

### `/ntm:theme-builder`

Builds a theme with you from something you enjoy, like a show or a book. Setup
runs it for your first theme; run it again any time you want another. It can
also add to a theme you have, so its reminders repeat less. Your themes take
turns, a week each. If you stop partway, it picks up where you left off.

## Task management

These skills plan your days and keep your task list tidy. Some run on their own
from your scheduled jobs; you can run any of them yourself, any time.

### `/ntm:today`

Lists what's planned on your task list: every open task planned for today. Add a
few words to narrow it down, such as `/ntm:today errands` for today's errands
only.

### `/ntm:plan`

Picks what you'll work on each day: one small task a weekday, unless you chose
otherwise in setup. Scheduled jobs plan your week ahead, and each morning move
unfinished work to today. Run it yourself to plan together, such as
`/ntm:plan next week around the garage`.

### `/ntm:pause`

Skip days you want to take off, such as a holiday or a busy week, so nothing new
gets planned for them. Example: `/ntm:pause next week`, or run it alone to see
which future dates are paused.

### `/ntm:review`

Goes through your task list with you, a project at a time: closes what's done or
no longer needed, then estimates each task and breaks up the big ones. Stop
whenever you like.

## Price watch

These skills keep an eye on the things you want to buy, so you can wait for a
good price instead of buying them now to remember them. The price watch runs on
its own each day.

### `/ntm:run-price-watch`

Checks the things you want to buy, the tasks in the project you picked for them
in setup, and tells you when one is a good deal today, with a link to the store.
Its daily result, in the scheduled task, gives each deal's full details, and
lists any item that needs something from you, such as a target price.

### `/ntm:sync-price-watch-to-amazon`

If you turned on Amazon price alerts, this sets one for each item you're
watching, and removes the alerts for tasks you've closed. Run it in chat, in a
browser signed in to Amazon. The price watch tells you when it's time.

## Skills that run on their own

These run from your scheduled jobs, from other skills, or when you ask, so they
stay out of the `/` menu. To run one yourself, ask for it in chat.

### `ntm:self-test`

Tries out everything setup built, and cleans up after itself. When your task
list can't delete a task, it tests on one of your open tasks and puts it back.
With none, it asks for one thing you need to do, and adds it as your first task.
It ends with a test message, on your phone if you use Pushover. When setup asks,
once you've installed the plugin it built, say "run the ntm self-test" in a new
chat.

### `ntm:style`

Writes ntm's messages to you in the theme you created during setup, so they
sound like something you enjoy and keep changing instead of repeating. Each one
aims to get a reaction out of you, a laugh or a sting. A task you keep putting
off gets a stronger nudge the longer it slips. Ask in chat for something in your
style, or to change how your reminders sound. When a reminder is a keeper or has
gone stale, say so in its chat, and ntm notes it to keep your reminders fresh.

### `ntm:ready-check`

Checks that ntm can reach your task list, and says how to fix it when it can't.
Your scheduled jobs run it first. If something seems off, ask in chat: "is ntm
ready?"

### `ntm:refresh-picks`

Keeps your reminders changing week to week. It chooses, from your theme, who or
what tells each one and what it draws on, and chooses again when those run out
or you build a new theme. It also checks your theme's size: when it has too few
entries for the messages you get, it adds a few each week if you chose Surprise
me, or else your weekly setup tells you how to grow it. Your weekly setup runs
it for you.

### `ntm:recalculate-theme-scores`

Sees which of last week's messages got you to act on your tasks, and tunes your
theme toward what worked. Your weekly setup runs it for you.

### `ntm:reminder`

Sends your morning, afternoon and evening reminders to your phone, in the style
you set up. Scheduled jobs run it for you at the times you picked. Each job's
chat in Claude shows the reminder, then a link to each task it's about.

### `ntm:clean`

Clears dates on previously planned tasks that didn't finish, removes pause dates
that have since passed, and takes closed tasks out of their projects when your
task list app counts them against its limits. Your weekly setup runs it for you.
