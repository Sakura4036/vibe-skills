# Maintaining vibe-skills

Ship every workflow that `$vibe` offers inside `skills/vibe/`. Installing that directory alone must give a fresh agent the instructions, examples and helpers it needs. Implement new behavior here or adapt it into the package with any required attribution. Keep external skill repositories, global companion installs and plugin discovery out of command execution and project setup.

Target projects supply their own code, test tools, credentials and environments. A project-local `verify-*` skill is an output of this workflow and can be reused when present. Validate changes using a copy of the packaged skill and a disposable target project.

Create disposable test repositories and real delivery rehearsals in `tests/cases/`. The parent repository ignores the entire `tests/` tree. Keep each case’s Git history, remotes and run evidence independent. Confirm the target repository with the user before publishing a rehearsal PR.
