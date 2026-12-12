# Frames (Delta)

How the app feels: smoothness, dropped frames, how quickly it answers a touch, haptics. Numbers aren't enough here, because the user's hands are the test: a day of changes that measured better was once judged worse on the device, side by side.

**Measurer** (sonnet): run the measurements your task names, each three times, interleaved with the build before the change, and write the numbers to your report. On the device, keep to the budget and rules in the project file: a small logger built into the app first; a profiler recording only when the logger can't answer the question, and every recording counted.

**Analyst** (opus): work out why from the numbers and the code, and propose one change: the one with the most to gain. Say what the user should feel, and where. Leave the analysis as a script in the run folder, with the command to run it, so each later round is compared by re-running it on the new logs rather than by a new analyst: in the run this came from, two later rounds were each read in two commands.

Then a builder makes that one change, the user judges it beside the build before it, on the device, and only then comes the next change. The user's verdict goes in the report and the runs log.
