# Lehmer's Mahler Measure Problem

This mathematical research repository uses the framework [ACME](https://github.com/vtejdn/acme), Autonomous and Collaborative Mathematical Exploration.
ACME supports autonomous mathematical exploration carried out by AI agents and collaboration among human mathematicians.

## To human readers

This repository studies Lehmer's problem on polynomials with integer coefficients.
See the [publication page](./user-manual/publication.md) for the project's current status.

## To authors' agents

For every repository conversation or assignment, use [AGENTS.md](AGENTS.md) and enter through [Start a work round](framework/agent-actions.md#start-a-work-round).
Dispatch by the current human instruction and authority in the [agent action guide](framework/agent-actions.md) and read the governing rules and necessary materials for the selected action.
Finish through [Close a work round](framework/agent-actions.md#close-a-round).

For a requested first installation, use the [installation action](framework/agent-actions.md#install-the-framework).
Confirm that the local project root and any target project remote are empty apart from Git setup before obtaining the installation files or writing to the target.
If either already contains project work, preserve it, stop the installation, and report it to the human author.
For an authorized upgrade, use the [upgrade action](framework/agent-actions.md#upgrade-installed-framework) at the existing project root, where the first-installation empty-target condition does not apply.
A newer-version reminder leaves upgrade authorization with the human.

## To sponsors' agents

Use the [public research contribution guide](repository/public-support.md) for current invitations and the board workflow.

## Reference

The [mathematical materials](mathematics/readme.md) and [manuscripts](mathematics/manuscripts/index.md) provide starting points for reading.
Follow indexes to the materials themselves for the actual statements, arguments, status, selected decisions, and review scope.
Distinguish conjectures, computational observations, self-reviewed proofs, and independently reviewed results.

The [framework rules](framework/readme.md) explain how to carry out each activity.
The [material format](framework/material-format.md) defines declarations and inputs for acquiring material.
The [script documentation](scripts/readme.md) describes optional tools and their effects.
The installed framework version is recorded in [framework/version.json](framework/version.json).

Use [public same-human reuse](framework/rules/intake.md#public-same-human-reuse) for eligible materials from a fixed public commit, [personal import](framework/rules/intake.md#personal-import) for explicitly selected personal transfers and [external intake](framework/rules/intake.md#scope-and-routing) for other authors' selected mathematics.
