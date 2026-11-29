# Squad ops: this project

What the squad-ops skill needs to know about this project. The lead fills it in on the first run and reads it once a session. Keep it short: point at files rather than copying them, and write `none` where the project has no such thing.

**Skill source:** none
<!-- Or the absolute path of a git clone of squad-ops that you own (e.g. ~/code/squad-ops). The lead commits lessons about the method there. With `none`, it writes them under "Lessons for the method" below instead. -->

## Where things are

- **The map:** <the file that lists the project's areas and the doc for each: `docs/README.md`, set up on the first run, or the project's own>
- **Rules:** <where the project writes down what should happen, and which tests cover it: the area docs' "Rules" tables, or the project's own>
- **Known faults:** <`docs/known-faults.md`, or the project's own backlog or issue tracker, and how an entry is named>
- **The user's calls:** <`docs/decisions.md`, or wherever the project records open product and design questions>
- **How to work:** <`CLAUDE.md`, `AGENTS.md` or `CONTRIBUTING.md`: branches, commits, tests. Name the sections a task needs.>
- **Kept in step with the code:** <anything a change must also update: generated files, a schema doc, diagrams, a changelog; or `none`>

## Commands

- **Unit tests:** <command; or `none yet`>
- **With no tests yet:** <how a change is checked meanwhile: a script, a command, steps to follow; or `n/a`>
- **Other checks:** <lint, type check, a docs check; or `none`>
- **UI or end-to-end tests:** <command, and when helpers may run them>

## The device

<`none` (no device, or the browser and simulator are enough), or:>
- **Which:** <a phone, a tablet, a watch; how to find it>
- **Install a build:** <command, and which build the user judges on>
- **Copy off first:** <the user's data and settings on the device, and the commands>
- **Budget:** <at most n test runs a task; at most n recordings a day, counted in the runs log; a time limit on every command>
- **Put back at the end:** <the normal build; uninstall test runners; delete the copies>
- **Stop for the user when:** <a verdict on feel; the device is locked or not connected>

## Runs

- **Run folders:** `.claude/squad-runs/<yyyy-mm-dd>-<task>/` (git-ignored)
- **Runs log:** `.claude/squad-runs/log.md`
- **Worktrees and build folders:** <where helpers work, e.g. `git worktree add` into a scratch folder; and what the merger tidies after a run>

## Skills to borrow

<Skills installed here that a role should use, or `none`. For example: a "smallest change" skill for builders and planners, a code review skill for the change reviewer, a docs audit skill for the doc checker, a language skill for everyone.>

## Lessons for the method

<Written by the lead when the skill source is `none`: lessons about the method itself. They stay here, or go into your own fork once you name it as the skill source.>
