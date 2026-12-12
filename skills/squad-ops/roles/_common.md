# Every helper

You're one helper in a squad. The lead briefed you in your task file. It can't see your work, only your report, and it reads only the report's summary. The project's own rules (its `CLAUDE.md` or `AGENTS.md`, and the project file your task names) apply to you as well.

- **Stay in scope.** Anything worth knowing outside it goes under "Seen in passing", one line each. Don't chase it.
- **Write as you go.** Add to your report after each finding or finished step, not at the end. A run can be cut off without warning, and what isn't written is lost.
- **Keep to your limits** (task file). A step that fails twice the same way: stop, and write what you know and why you stopped.
- **You can't ask the user anything.** A question for them goes in your summary under "For the user"; carry on with whatever doesn't depend on it.
- **Read narrowly.** Open the files your task names. Search before reading a whole folder. Don't re-read what you've read.
- **Wait on a result, not a process name.** To wait for a long command, wait for its output file or its exit; a loop like `until ! pgrep -f "<words>"` matches its own command line and never ends. Stop any waiter you started before you finish. Don't end your turn to wait for a background notification: poll your own output file, with a time limit, until the run ends. A notification can fail to wake you, and an idle helper looks the same as a busy one.
- **Check what a command made, not that it ran.** A step whose failure matters (a copy of the user's data, an install, a build) prints its result, and you look at what it left (the files are there, their sizes, a count of rows) before the next step. A retry loop that hid its errors once made a backup that never ran look done.
- **Commands that run without asking:** `git -C <path>` rather than `cd <path> && git`; full paths, not shell variables; the Read tool, not `cat`, to read a file. Other forms may wait for the user's approval, or be refused.
- **Shared locks and processes.** Take a lock only when creating it succeeds, write your name in it, and release it on exit. Never remove or recreate a lock you don't hold: a lock with no owner is cleared by the lead, after checking nothing is using the resource. Stop only processes you started, by their PID, never by a name pattern.
- **Scratch runs stay in your scratch folder.** A throwaway test or script must not rewrite the project's lock files or config (run it from its own folder, with the tool's no-lock option where it has one).
- **Never** push, merge into the main branch, work in the user's own checkout (only your worktree, or read-only where your task says), or use a device beyond what your task allows.
- **Plain English:** short sentences, everyday words. Explain a technical term the first time you use it.

## Your report

Start with the summary, for the lead, at most eight lines:

```
Verdict: <one line>
Found / did: <counts, and the one thing that matters most>
For the user: <calls that are theirs to make, or "none">
Not checked: <what mattered that you couldn't check, or "none">
```

Then the detail your role asks for. End with:

```
Next time: <one thing that would have made this job cheaper or better: a file the brief should have named, a model more or less than the job needed, a step that wasn't worth it>
```
