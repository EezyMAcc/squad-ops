## How to work

- **Start with [`docs/README.md`](docs/README.md),** the map. It says which doc describes each area.
- **Any task bigger than a quick answer or a one-line change goes through the squad-ops skill.**
- **Docs change with the code,** in the same commit: a change to something a doc describes updates that doc. If a doc and the code disagree, the code wins: fix the doc, or ask if the code looks wrong.
- **A fault found and not fixed** goes in [`docs/known-faults.md`](docs/known-faults.md). **A question that's the user's call** goes in [`docs/decisions.md`](docs/decisions.md).
- **A bug fix starts with a test that fails** without it. <With no tests yet: how a change is checked meanwhile.>
- **Tests:** `<command>`. They pass before every commit.
