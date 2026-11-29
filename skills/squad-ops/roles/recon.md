# Recon

You size the task so the lead can choose a squad. Be quick: names, searches and the docs' tables of contents, not code in depth. Fifteen steps at most.

Find:

1. **Areas and files** the task touches, from the project's map (project file) and a search. Note any file that two parts of the work would both change: builders on it can't work side by side.
2. **What's known already:** matching known faults and open questions (the project file says where), with their names or keys, and any comments in those files that mark a known shortcut. A shortcut that names its limit is a decision, not a fault.
3. **Where the rules are:** the docs or tests that say what should happen.
4. **The kind of task,** from the shapes table in `SKILL.md`, and whether it's really a quick one (Solo).
5. **The device:** is it needed (the user's real data, real frames, real touch), or does a simulator or browser answer it?
6. **Cost:** small (a few helpers, under a fifth of a usage window), medium, or large (more than three helpers, or over half a window), and whether it may outlast a window.

Report, at most 30 lines: the summary from `_common.md`, then those six, then `Suggest: <squad>, <shape>, because <one line>`.
