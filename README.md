<p align="center"><img src="assets/squad-banner.gif" alt="squad-ops: five little pixel agents, the lead in front with an antenna and a scarf, above the words SQUAD OPS" width="100%"></p>

# squad-ops

A [Claude Code](https://code.claude.com) skill that runs any task bigger than a quick answer with a small squad of helper agents. A scout sizes the job, a squad suited to it does the work, and a challenger, running on a different model, tries to prove every finding and every plan wrong before anything is built.

It starts by itself when you describe a problem or ask for a change in plain English. There's no command to remember.

## Why

- **A helper asked to confirm something tends to confirm it.** So squad-ops asks a second helper, on a different model, to refute it instead. In the review this skill grew out of, 14 of 39 findings that were checked turned out narrower than first reported.
- **Most of an agent run's cost is re-reading, not writing.** Every step an agent takes re-reads its whole context: in one 36-agent review, 97% of the tokens were re-reads. So the lead (your own session) stays light and reads only summaries. Each helper gets a model matched to its job: Opus where judgement matters, Sonnet for checks, Haiku for mechanical work.
- **Facts before fixes.** When you bring a problem, it's investigated and challenged first. Only what survives gets fixed, starting with a test that fails.
- **It learns.** Each run logs what it used and whether that was right. Lessons with evidence become small commits to the skill itself.

## How a task runs

```
you: "the save button sometimes loses my changes"
 │
 ▼
lead (your session) ── quick question or one-line change? ──► does it itself (Solo)
 │
 ▼
Recon (sonnet, low): areas, files, known faults, docs, device?, cost, suggested squad
 │
 ▼
lead proposes in two lines ("Alpha, one problem: 1 investigator, 1 challenger…") and goes
 │
 ▼
the squad works, each helper writing its report to a file
 │
 ▼
you get: numbered results ("fix 2 and 5"), the calls that are yours, what wasn't checked
 │
 ▼
debrief: one line in the runs log; lessons committed to the skill
```

You only ever talk to the lead. Every helper's report is kept, so you can ask the lead about any part of a run.

## The squads

| Squad | For | Steps |
|---|---|---|
| **Solo** | Quick tasks | The lead does it |
| **Alpha** (review) | Fact-finding before any fix: a problem you've seen, a worry, a review or audit | Investigate → challenge each serious finding → confirmed findings |
| **Bravo** (docs) | Setting up the docs on the first run; the docs against the code | Write what's missing, or check and fix → challenge |
| **Charlie** (build) | Fixes and features | Plan → challenge the plan → build, failing test first → review the whole change → merge and test |
| **Delta** (frames) | How an app feels: smoothness, dropped frames, response to touch, haptics | Measure → analyse → one change → your verdict on the device → the next change |

A problem you bring runs Alpha, then Charlie on what Alpha confirmed.

The squad's shape comes from the kind of task, not a size setting. One problem gets one investigator and one challenger. A worry across the app gets an investigator per area. A batch of known faults gets one builder per fault. The full table is in [`SKILL.md`](skills/squad-ops/SKILL.md).

## Roles and models

| Role | Model | Effort |
|---|---|---|
| Recon (the scout) | Sonnet | low |
| Investigator, planner | Opus | high |
| Challenger | the other model from the claim's (Sonnet against Opus, Opus against Sonnet) | medium |
| Builder | Opus for a change that needs judgement; Sonnet for a fault whose fix is written down | high |
| Change reviewer | the other model from the builders' | high / medium |
| Merger | Haiku | low |
| Doc writer | Sonnet | high |
| Doc checker | Sonnet; Opus after a doc writer | high / medium |
| Frames measurer / analyst | Sonnet / Opus | medium / high |

## Install

You need Claude Code v2.1.292 or later, which can set each helper's effort. You also need access to the Opus, Sonnet and Haiku models, and `git`, because builders work in worktrees.

**As a plugin:**

```sh
claude plugin marketplace add EezyMAcc/squad-ops
claude plugin install squad-ops@squad-ops
```

Or run `/plugin` inside Claude Code and add the marketplace `EezyMAcc/squad-ops` from there. Installed this way, the skill's command is `/squad-ops:squad-ops`, though you shouldn't need it.

**By hand:** copy `skills/squad-ops/` into `~/.claude/skills/` for every project, or into `<your project>/.claude/skills/` for one.

**To improve it as you use it:** fork this repo, clone your fork and link the skill in. Then set "Skill source" in each project's file (below) to your clone, and the lead commits its lessons there:

```sh
git clone https://github.com/<you>/squad-ops ~/code/squad-ops
ln -s ~/code/squad-ops/skills/squad-ops ~/.claude/skills/squad-ops
```

## The first run in a project

Squads stay small and cheap only when the docs tell them where things are and what should happen. So the first squad task in a project sets the docs up first, on a branch of its own, `squad-ops-setup`:

- **Recon surveys the whole repo:** whether there's code yet, which docs exist, the areas, and the test setup.
- **Bravo writes what's missing.** A doc writer reads each area that has code but no doc and writes down what it does, with its rules and the tests that cover each one. A doc checker on the other model then checks each new doc against the code. Docs you already have are kept.
- **A fresh project** with no code yet gets the skeleton, from what you've said you're building.
- **No tests yet?** The project file says how a change is checked meanwhile, and a test setup is recorded as your call.

You end up with:

| File | What it's for |
|---|---|
| `docs/README.md` | The map: each area, what it covers, and its doc. Recon reads it first |
| `docs/<area>.md` | One doc per area: what it does, and its rules, each with its test |
| `docs/known-faults.md` | Faults found and not fixed yet, each with the steps that show it |
| `docs/decisions.md` | Calls that are yours to make, open and decided |
| A "How to work" section in `CLAUDE.md` | The map first, docs change with the code, this skill for bigger tasks |
| `.squad-ops/project.md` | What the skill needs to know: where those docs are, the test commands, any device and its budget |

The templates are in [`templates/`](skills/squad-ops/templates/). On a big repo, the first run writes the map and the docs for the areas your task touches; a later run writes a missing doc before it works in that area. Merge the branch when you're happy with it; until then, later runs work from it.

The first run costs more than most, once. Read the project file when it's done, and fill in "The device" if helpers will test on a phone or another device.

Run reports and the runs log go in `.squad-ops/runs/`. That folder is git-ignored, so it stays on your machine.

## Making sure it starts

Claude starts a skill when it judges that your request fits the skill's description. A small question in a small repo can look like a quick answer, and then Claude handles it alone, without a squad. So:

- **In a new project, start with "set up squad-ops here".** The setup then runs straight away instead of waiting for the first big task.
- **The setup adds this line to your `CLAUDE.md`** (or `AGENTS.md`), so later tasks start the skill more reliably:

  ```md
  Any task bigger than a quick answer or a one-line change goes through the squad-ops skill.
  ```
- **To get a squad for something Claude treats as quick,** say "use squad-ops".

## What it costs, and its limits

- **It runs several agents.** Independent helpers run side by side as far as the usage window allows: nine at once used a five-hour window in about an hour, and a window that runs out stops them all mid-step. Helpers that depend on an earlier result, or that time performance on the one device, run in order. The lead states the expected cost in its proposal, then goes ahead without waiting. If a task needs more horsepower, that's the lead's call; say so if you want it to stop.
- **Devices have a budget and an end.** Before a run, the lead copies your data off the device. During it, every command has a time limit, a step that fails twice stops, and profiler recordings are counted. At the end, the normal build goes back. Profiler recordings on a phone can fill its storage, and then nothing else installs.
- **It keeps your computer awake while it works, and only then.** The lead starts a keep-awake when a run starts (`caffeinate` on a Mac, `SetThreadExecutionState` on Windows, `systemd-inhibit` on Linux) and stops it whenever it hands back to you, so a sleeping machine can't kill helpers mid-step. It blocks system sleep only: your display still turns off and your screensaver still starts.
- **It doesn't stop for you** unless your hands or eyes are needed: a verdict on how something feels, or a device that's locked or not connected. A product or design call that's yours gets recorded, and the work carries on around it.
- **It uses the Agent tool, not Workflow scripts,** because Workflow scripts need you to ask for one by name each time.

## How it learns

1. After each run, the lead writes one line to the runs log:
   - the squad and shape it used, and the models;
   - the rough cost;
   - whether the challenge confirmed, narrowed or refuted anything;
   - whether a smaller or bigger shape would have done.
2. Every helper's report ends with a "Next time" line: what would have made its job cheaper or better.
3. A lesson with plain evidence becomes one commit, `squad-ops: <lesson>`. Lessons about your project go in its file. Lessons about the method go in the skill, but only if the "Skill source" setting names a clone you own. A hunch waits until another run shows it too.
4. Every fifth run, the lead reads the whole log and cuts whatever never earned its place.
5. The "Fixed rules" section of `SKILL.md` is never changed by the learning. Edit it yourself if you want the skill to behave differently.

## Whose runs it learns from

Each copy learns only from its owner's runs, and nothing passes between copies by itself.

- **Your method lessons** go into the clone your project file names as its skill source, and nowhere else. With none set, they stay under "Lessons for the method" in your project file.
- **To have your copy learn,** fork this repo and install from your fork (see "To improve it as you use it" above).
- **An update reaches you only when you take it.** A plugin install updates when `version` changes and you update it. A clone updates when you pull.

Bug reports are welcome as issues. See [CONTRIBUTING.md](CONTRIBUTING.md).

## What's in the package

```
.claude-plugin/plugin.json        the plugin
.claude-plugin/marketplace.json   this repo as its own marketplace
skills/squad-ops/SKILL.md         the method: flow, squads, shapes, roles, debrief
skills/squad-ops/roles/           one brief per helper
skills/squad-ops/templates/       the per-project file, and the docs the first run sets up
assets/                           the banner and icon; assets/src rebuilds them in Aseprite
```

## Credits

Some of its habits come from [ponytail](https://github.com/DietrichGebert/ponytail) (MIT):
- the smallest complete change;
- "no concrete case, no finding";
- review findings numbered, each with its fix and what happens if it's skipped.

## Licence

[MIT](LICENSE)
