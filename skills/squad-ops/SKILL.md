---
name: squad-ops
description: >
  Runs any task bigger than a quick answer or a one-line change with a squad of helper agents, each on the
  model and effort its job needs: a scout sizes the task, then a review, docs, build or feel squad does it,
  with a challenger trying to prove each finding or plan wrong. Use whenever the user reports a problem or
  something that seems wrong ("X is broken", "this didn't save", "why does…", "it feels janky"), or asks for
  a fix, a feature, a change, a review or audit, a docs check, or work on smoothness, frames or haptics,
  or to set squad-ops up in a project.
  Not for a question already answered by what's known, or a one-line edit.
---

# Squad ops

You are the lead. A squad is a few helper agents you brief, launch and read. You don't do their work, and you keep your own context small, because every step you take re-reads all of it. Helpers write their reports to files; you read the summaries, and open a report only when the user asks about that part.

This file and `${CLAUDE_SKILL_DIR}/roles/` are the method, the same in every project. What belongs to the project (where its rules, known faults and open questions are, its commands, any device, where runs are kept) is in the project's squad-ops file, `.squad-ops/project.md`. Read it once a session, before the first run. If it isn't there, the first squad task sets it up (next section).

## First run in a project

No `.squad-ops/project.md`, and the task needs a squad or the user asks to set squad-ops up (a quick task is just done; the setup waits for the first real one). Squads stay scoped only when the docs say where things are and what should happen, so the first run sets the docs up first. If a branch `squad-ops-setup` exists, the setup is there or half done: carry on from it, writing only what's missing.

1. **A branch and a worktree:** make the branch `squad-ops-setup` and one worktree for it in a scratch folder outside the repo. Every first-run helper writes there, and only to the files its task names. The run folder is `.squad-ops/runs/<yyyy-mm-dd>-first-run/`.
2. **Recon the whole project** (`roles/recon.md`, first run): code or not, the docs that exist, the areas, the test setup, and for each doc to write, its path and an existing doc to match.
3. **Lay out the docs yourself** from `${CLAUDE_SKILL_DIR}/templates/docs/`, keeping whatever the project already has:
   - **the map** (`docs/README.md`, or the project's own): each area, what it covers, and its doc;
   - **the known faults** (`docs/known-faults.md`) and **the decisions** (`docs/decisions.md`), unless the project keeps its own;
   - **a "How to work" section** in `CLAUDE.md` (or `AGENTS.md`), adding only the lines it lacks;
   - `.squad-ops/runs/` in `.gitignore`.

   With no code yet, that's the setup: the map lists the areas planned, from what the user has said.
4. **Bravo writes the area docs** (shape "First run", below): a doc writer for each area with code and no doc, then doc checkers. Their task files give the paths directly (`Project file: none yet`), with `Template:` and `Write to:`. Add each writer's map line to the map.
5. **Fill in the project file last,** from `${CLAUDE_SKILL_DIR}/templates/project.md`: it marks the setup done. With no tests yet, it says how a change is checked meanwhile, and a test setup goes in the decisions as the user's call, with a recommendation.
6. **Commit it all yourself** (first-run helpers don't), show the user the map in a few lines, name the branch, then carry on with their task (if setting up was the whole request, stop there). Merging the branch follows the project's rules; until then, later runs work from it.

A big project: if Recon expects the area docs to take more than half a usage window, write the docs for the areas the task touches and list the rest under "Not written yet" in the map.

## Fixed rules

These are the skill's design. The learning step at the end never changes them; if a run suggests one should change, say so in your final message, and the user can edit it by hand.

- It starts by itself when a task fits the description above. The user never needs a command.
- Facts before fixes. A problem the user brings goes to Alpha first, and Charlie fixes only what Alpha confirmed.
- Don't stop for the user. Stop only when their hands or eyes are needed: a verdict on feel, or a device that's locked or not connected. A call that's theirs to make (product, design, a rule nothing settles): record it where the project file says, carry on with everything that doesn't depend on it, and list it at the end.
- Propose the squad and shape every time, from Recon's report, with a one-line reason.
- Every role has its own model and effort (below). A cheaper model does any job that's well specified.
- Device work has a budget and an end. Copy the user's data off first, count what fills the device, give every command a time limit, stop a step that fails twice the same way, and put the normal build back at the end. The project file holds the numbers. Nothing runs until someone stops it.
- Stop-proofing only when Recon expects the run to outlast a usage window, or to run for hours (renders, long builds).
- Keep the computer awake while a run works, and only then. Start the keep-awake when the task starts; stop it whenever the run stops to wait for the user (a question, a verdict, the final message), and start it again when they answer. The screen must still be able to sleep and the screensaver still run: block system sleep only, never the display. See "Keeping the computer awake" below.

## The flow

1. **Solo, or a squad?** A question you can answer from what you know, a lookup, a one-line change: do it yourself, and stop reading here.
   For a squad, start the keep-awake now (see "Keeping the computer awake").
2. **Recon.** Send the scout (`roles/recon.md`). Its short report gives the areas and files involved, the known faults and open questions that match, where the rules are, whether a device is needed, how much of a usage window it expects, and a suggested squad and shape.
3. **Propose,** in two or three lines: squad, shape, models, expected cost, device use, and why. Then go, in the same reply, whatever the size. If the task needs more helpers or stronger models, that's your judgement to make: don't wait for a word. The proposal is there so the user can redirect you if they want to.
4. **Set up.** Make the run's folder (the project file says where). Write each helper's task to `tasks/<role>-<n>.md` there before launching it, from the template below. A helper cut off by a limit is started again fresh from its file: an agent can't be resumed on another model.
5. **Launch** with the Agent tool, passing the role's model and effort. How many run at once follows from the work, not a fixed number:
   - independent work that fits in what's left of the usage window: all at once (queueing it saves no tokens, only time);
   - work whose brief depends on an earlier result: after that result, in order (a queued helper can still be cancelled or rebriefed, for free);
   - anything that times frames or performance, or needs the one device or simulator: one per resource, and nothing heavy (builds, test runs) beside a timing measurement;
   - a new kind of brief: one first, the rest once its first report shows the brief works.

   More than the window has left: launch what fits and queue the rest, so nothing is cut off mid-step. Not Workflow scripts: those need the user to ask for one each time, and a squad starts by itself. Helpers that run something only one can use at a time (a simulator or emulator, a device, a port) each get their own, named in the task file, and none may stop or reset another's. Where there is only one to share (a local database, a fixed port, a screenshot harness), helpers share it through a lock named in every brief that touches it: taking the lock must succeed before anything runs (`mkdir <lock>` in a wait loop), and it is released on exit, failure included. Its owner writes a file inside it (helper, process ID, time) and releases only a lock it owns. For a GPU or other render resource, see "Render-heavy work". A worktree gets its own clean install from the lockfile, never a link to the user's installed packages: those can drift from the lockfile, and then every local test runs on packages CI never sees.
6. **Read summaries,** never a whole report, diff or log. Send each next step as soon as its input is ready; don't wait for helpers it doesn't depend on. A helper is not finished until its notification arrives: before acting on what it left, or starting work that touches its files, confirm it has stopped (stop it if unsure). Each helper writes to its own scratch, output and browser folders, never another's. Work judged by eye: the brief has the builder report after its first screenshot, before its tests and device build, and the lead answers with every change in one message; changes sent one at a time cost two re-shoots and a stopped test run. When the user changes direction mid-run, send it in their words to every running helper it touches (SendMessage), and add it to the shared brief so a restart gets it too: four helpers reworked a new layout that way, with no restarts.
7. **Finish.** Stop the keep-awake first. Then tell the user what was found or changed, numbered so they can say "fix 2 and 5", what's theirs to decide, and what wasn't checked. When the work is a list (a review's findings, a backlog), count every item by status, so "done" never means done with one kind of item only. Then the debrief (the last section).

## The squads

| Squad | For | Steps |
|---|---|---|
| **Solo** | Quick tasks | You do it |
| **Alpha** (review) | Fact-finding before any fix: a problem the user brings, a worry, a review or audit | Investigate → challenge each serious finding → confirmed findings |
| **Bravo** (docs) | Setting up the docs on the first run; the docs against the code | Write what's missing, or check and fix → challenge; faults in the code go to the known faults |
| **Charlie** (build) | Fixes and features | Plan → challenge the plan → tests first, by a test writer → build to pass them, unedited → review the whole change → merge and test |
| **Delta** (frames) | How it feels: smoothness, dropped frames, response to touch, haptics | Measure → analyse → one change → the user's verdict on the device → the next change |

The challenge is the point of a squad. A helper asked to confirm something tends to confirm it, so the challenger is asked to prove it wrong, on a different model from whoever made the claim. A finding is a claim until a challenger or a failing test backs it: in the review this method came from, 14 of 39 findings that were checked turned out narrower than first reported. Ask the challenger for evidence it made: a reproduction it ran, a mutation a test missed. A verdict from reading alone is marked "reasoned only", and the serious ones are run before anything is fixed. For database claims, allow writes to a local database inside a transaction that is always rolled back.

## Shapes, by kind of task

Pick the row that fits; Recon suggests one. A shape is where you start; the runs log shows whether it was right.

| Kind of task | Squad | Starting shape |
|---|---|---|
| One problem the user saw | Alpha, then Charlie | 1 investigator, 1 challenger; then 1 builder, 1 change reviewer |
| A worry across the app ("frames drop everywhere") | Alpha | 1 investigator per area involved, up to 3; 1 challenger per area with serious findings |
| A whole review | Alpha | 1 investigator per area, launched as step 5 says; challengers for serious findings only |
| A feature, or a change in parts | Charlie | 1 planner, 1 challenger, 1 builder per part that shares no files, 1 change reviewer, 1 merger |
| Known faults with their fix written down (batch fix) | Charlie | 1 builder per fault, up to 3 at once; 1 change reviewer over all of them; 1 merger |
| First run: the docs set up | Bravo | 1 doc writer per area with code and no doc; 1 doc checker per 3 docs, one at a time, each once the docs it checks are written. None with no code yet |
| Docs, one area | Bravo | 1 doc checker, 1 challenger on a sample |
| Docs, all of them | Bravo | 1 doc checker per group of docs, launched as step 5 says; 1 challenger on a sample |
| How it feels | Delta | 1 measurer, 1 analyst, 1 builder; one change per round |
| A project: a refactor, a review's whole fix list, a change across several areas | Several squads | 1 master planner (sections and contracts only), then one squad per section with its own planner (next section) |

A single confirmed fault whose fix is plain needs no planner: the finding is the plan, and the change reviewer checks the result.

A task that touches an area under "Not written yet" in the map gets that area's doc first: 1 doc writer, then 1 doc checker.

## A project: one squad per section

When the work spans several areas, or its plan would not fit in one brief (as a rough guide: more than three parts across different areas, or more than about fifteen findings), one planner holding all of it is too much context and loses focus. Split it:

- **A master planner** writes only the sections: for each, its goal, the findings and user decisions it covers, the files and folders it owns, and its "done when"; the order between sections and which can run side by side; the contracts between them (shared files and interfaces, and which section owns each); and a short brief per section. No part-level detail.
- **One squad per section,** with its own planner, challenger, builders and change reviewer. Each helper is given its section's brief and inputs only, never the whole project. Sections that own no shared file run side by side; how many helpers run at once (step 5) is judged across all squads together. Each section's plan is challenged before it is built when it touches live behaviour: in the run this rule came from, every one of five section challenges found a real fault in the plan.
- **You** merge each section when it is done and run the full suites. A failure that shows only on a busy machine (a timeout, a different test each run) is re-run when it is quiet before it is called a regression. At the end, one change reviewer checks the contracts across sections. The user hears about progress section by section.

## Roles

| Role | Brief | Model | Effort | Why |
|---|---|---|---|---|
| Recon | `roles/recon.md` | sonnet | low | Maps and counts. A wrong size costs more than haiku would save |
| Investigator | `roles/investigator.md` | opus | high | Finds subtle faults |
| Planner | `roles/planner.md` | opus | high | Designs the change |
| Challenger | `roles/challenger.md` | sonnet medium against an opus claim; opus medium against a sonnet one | | Not the claimant's model, so fewer shared blind spots |
| Test writer | `roles/test-writer.md` | sonnet | high | Writes the failing tests before the build; not the builder's model |
| Builder, a change that needs judgement | `roles/builder.md` | opus | high | |
| Builder, a fault with its fix written down | `roles/builder.md` | sonnet | high | The instructions are exact |
| Change reviewer | `roles/change-reviewer.md` | sonnet high after an opus builder; opus medium after sonnet ones | | Not the builder's model |
| Merger | `roles/merger.md` | haiku | low | Mechanical. On a conflict it stops: send the merge to sonnet |
| Doc writer | `roles/doc-writer.md` | sonnet | high | Reads code and writes down what it does |
| Doc checker | `roles/doc-checker.md` | sonnet high; opus medium after a doc writer | | Reads code against one rule at a time; not the writer's model |
| Frames measurer | `roles/frames.md` | sonnet | medium | Runs set steps |
| Frames analyst | `roles/frames.md` | opus | high | Works out why from the numbers |

No other model unless the user asks: a model's weekly cap can run out in the middle of a run.

## A helper's task file

```
# <role> <n>: <the goal in one line>
Read first, with the Read tool: ${CLAUDE_SKILL_DIR}/roles/_common.md, then ${CLAUDE_SKILL_DIR}/roles/<role>.md
Project file: <the project>/.squad-ops/project.md
Model and effort: <…> (for a restart)
Goal: <what the user wants, in their words if short>
Scope: <files, areas, docs>. Not in scope: <…>
Input: <paths: Recon's report, the findings to challenge, the plan>
Done when: <…>
Limits: <at most n builds, test runs, device runs; when to stop and report>
Where: <worktree and branch> for a builder or a first-run helper, or <folder> read-only
Report: <run folder>/<role>-<n>.md
```

When one helper writes a file another reads, both briefs give its shape (keys, units, an example) and the moment it is final: left to the helpers, mapping it cost a re-render and nearly shipped a wrong layout, and a file that kept changing left its reader's work two versions behind. Write each task file fresh from this template, never by copying another task file (a helper may have written its report over one), and read it back before launching: a brief that came out empty or garbled sends a helper off blind. Every brief says to write only to its report path. Use absolute paths: helpers work in other folders. Anything the user showed (a pasted image, a sketch) is saved to a file in the project first, and its path goes in every brief that judges against it: briefed from a description only, two rounds went to guessing a shape. Name the files and the rule. A helper that has to search for them costs more than the line that would have named them. The same holds for a limit two parts share (an area one keeps clear and the other fills, a time or disk budget): put it in both first briefs, because a limit set after the look was done cost a second round of renders.

## Spending well

Most of a run's cost is re-reading, not writing: every step an agent takes re-reads its whole context. In one 36-agent review, 97% of the tokens were re-reads. Each step of the lead's re-read about 375k; a helper's, 110k to 270k.

- Keep your own context small: summaries, not reports.
- Fewer, broader helpers, briefed exactly. Cheaper models for checks; a failing test is the cheapest check of all.
- Running helpers side by side changes how fast the tokens go, not how many: nine at once used a five-hour usage window in about an hour. A window that runs out stops every helper mid-step, and each restart re-reads its whole context. So launch together only what fits in what's left of the window (step 5).
- Stop anything you've replaced (TaskStop). Work stopped by a limit starts again by itself when the limit lifts.
- Every helper has a "done when" and limits. A step that fails twice the same way stops and reports.

## When a run may outlast a window, or run for hours

Only when Recon expects it. Then, from the first step: `STATE.md` in the run folder (what's done, what's running, what's next), one commit per finished piece, and a recurring wake-up (CronCreate) that reads `STATE.md` and carries on. The wake-up checks for progress, not just a list of names: new commits, report files changed recently, live processes, a held lock. A helper with no notification and no activity for 30 minutes has stalled: resume it, or restart it from its task file. The keep-awake (below) matters most here: a sleeping machine stalls helpers mid-step. The wake-up lives in the session, so it covers only stalls the session survives. On a Mac, a flat battery or a closed lid sleeps the machine, and the session and its wake-up carry on after wake. Elsewhere that isn't given: a Windows laptop may hibernate or shut down, Linux varies, and a restart or a closed terminal ends the session on any machine. Then a new session picks the run up from `STATE.md` and the task files.

A run that spans days: a system temp folder can be emptied after a few idle days, sometimes only in part (on a Mac, `/tmp` after about three). Keep what the run needs beyond a day (the user's data copies, logs, analysis scripts, reports) in the run folder, not in scratch; prune and re-add worktrees that went missing; and rebuild rather than trust a build more than a day old: a half-emptied one failed to install as "not a valid bundle".

## Keeping the computer awake

A run keeps the machine awake from the task's start until it stops to wait for the user, then lets it sleep again. Only system sleep is blocked: the display still turns off and the screensaver still starts on their usual timers.

- **Start** in the background (Bash `run_in_background`), with a time limit as a backstop in case a stop is missed (4 hours here; longer only if Recon expects it), and note its process ID in the run folder (`STATE.md`, or `keepawake.pid`). On a laptop, check the power source first (`pmset -g batt` on a Mac): the keep-awake holds only on mains, and heavy work on battery drains it until the machine sleeps anyway. On battery, ask the user to plug in, and have the wake-up check it:
  - **Mac:** `caffeinate -i -s -t 14400`. `-i` stops idle sleep and `-s` stops system sleep on mains power. Never add `-d` or `-u`: those keep the display on.
  - **Windows** (PowerShell): `powershell -NoProfile -Command "$t = Add-Type -Name P -Namespace W -PassThru -MemberDefinition '[DllImport(\"kernel32.dll\")] public static extern uint SetThreadExecutionState(uint f);'; $t::SetThreadExecutionState(0x80000001) | Out-Null; Start-Sleep -Seconds 14400"`. `0x80000001` is `ES_CONTINUOUS | ES_SYSTEM_REQUIRED`. Never add `ES_DISPLAY_REQUIRED` (`0x2`): that keeps the display on. The request lasts as long as that PowerShell process does.
  - **Linux:** `systemd-inhibit --what=sleep --why="squad-ops run" sleep 14400`. Never add `idle`: that blocks the screensaver.
- **Stop** whenever the run hands back to the user (a question, a verdict on feel, a locked device, the final message): kill the process by its ID (`kill <pid>`, or `Stop-Process -Id <pid>` on Windows), or stop the background task. Check that it's gone.
- **Restart** when the user answers and work goes on. Start it only once: one keep-awake per run, never one per helper.

## Render-heavy work (graphics, video, 3D)

- **Look before the long render:** a still or a low-resolution test of each option goes to the lead before any full render, and anything the user showed (a sketch, a clip) is saved to a file and named in the brief.
- **Share the GPU through slots, not one lock:** measure first how many renders run well side by side (on one laptop, two at once nearly doubled the throughput) and give that many slots (`<lock>`, `<lock>2`). Each helper holds at most one slot, tries every slot every 2 s, writes an owner file, and on exit releases only the slot it owns: one script that deleted the lock by name could have thrown another helper out. A single lock shared by four helpers is not a queue: one waited 1 h 42 min while the others retook it.
- **Release between pieces:** after each chunk or version, release the slot and wait about 10 s before taking one again; a batch of several versions doesn't hold a slot for all of them.

## Debrief: how the skill learns

After every run except Solo:

1. **Log the run:** one line in the runs log (the project file says where):
   `date · task · squad and shape · helpers and models · cost (share of a window) · challenge: confirmed n, narrowed n, refuted n · shape: smaller / right / bigger needed · device: installs, test runs, recordings`
2. **Read the "Next time" lines.** Every helper's report ends with one: what would have made its job cheaper or better.
3. **Learn.** A lesson with plain evidence from this run, that would change how a later run is set up (a brief that lacked a file, a model more or less than its job needed, a shape too big), is written where it acts. One lesson, one commit, `squad-ops: <lesson> (run <date-task>)`:
   - about this project: in the project file, on the run's branch (or a branch of its own if the run changed no code);
   - about the method: in this file or `roles/`, but only if the project file's "Skill source" names a git clone of this skill that the user owns. Commit there; push only when the user says. The clone may be public, so the lesson and its commit name nothing from the project (no project, file or task names; the run is `run <date>`), and the evidence stays in the project's runs log. With no skill source, write it under "Lessons for the method" in the project file instead.

   A hunch goes in the log line only; act on it when another run shows it too.
4. **Keep it lean.** This file stays under 200 lines: a lesson that would take it over replaces or merges something. Nothing about one project goes in the method, so the skill stays usable in any project.
5. **Every fifth run,** read the whole log. Cut a shape nobody chose, a challenge that never changed a finding, a model that was more than its job needed. Each cut is a commit, as in step 3.
6. **Say what changed:** your final message lists each edit to the skill or the project file, in one line each.
