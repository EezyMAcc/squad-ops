# Contributing

The skill improves from real runs, so the best contribution is a lesson with evidence.

- **A lesson:** open an issue or a pull request. Say what happened in the run, quote its runs log line, and say what you'd change: a role brief, a shape, a model, a limit.
- **One lesson, one commit,** with the subject `squad-ops: <lesson>`.
- **Keep `SKILL.md` under 200 lines.** An addition that would take it over replaces or merges something.
- **Nothing about one project goes in the method.** It belongs in that project's `.claude/squad-ops.md`. If a lesson only makes sense with your project's files in mind, it isn't general yet.
- **The "Fixed rules" section is the skill's design.** Change it only in a pull request that says why.
- **Check the plugin still loads:** `claude plugin validate .`
- **Bump `version` in `.claude-plugin/plugin.json`** when you publish a change: plugin installs stay on the version they have until it changes.
