# Contributing

**Bug reports are welcome as issues:** what you asked for, what the run did, and its runs log line.

To have the skill learn from your own runs, fork it and name your fork as the skill source (see "Whose runs it learns from" in the README).

## Changing the method

These hold for every change to the skill, including the ones its learning makes:

- **One lesson, one commit,** with the subject `squad-ops: <lesson>`.
- **Keep `SKILL.md` under 200 lines.** An addition that would take it over replaces or merges something.
- **Nothing about one project goes in the method,** not even in a commit message. It belongs in that project's `.squad-ops/project.md`. If a lesson only makes sense with that project's files in mind, it isn't general yet.
- **The "Fixed rules" section is the skill's design.** It changes only by hand, with the reason in the commit.
- **Check the plugin still loads:** `claude plugin validate .`
- **Bump `version` in `.claude-plugin/plugin.json`** to release: plugin installs stay on the version they have until it changes, so lessons can be pushed as they come and released together.
