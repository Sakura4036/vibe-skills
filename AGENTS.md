# Maintaining vibe-skills

This repository is a personal skill collection. `skills/vibe/` is the core coding workflow; every other directory under `skills/` is a standalone skill with its own installation unit, and vibe must not depend on any of them at runtime.

Ship every workflow that `$vibe` offers inside `skills/vibe/`. Installing that directory alone must give a fresh agent the instructions, examples and helpers it needs. Implement new behavior here or adapt it into the package with any required attribution. Keep external skill repositories, global companion installs and plugin discovery out of command execution and project setup.

For an offered workflow unique to one reference repository, reuse that skill and its required resources with only the adaptations needed by vibe. For overlapping or similar workflows, use Matt Pocock's skill as the base and borrow specific improvements from pstack. Preserve the source's useful method and completion criteria. Vibe's accepted workflow governs local plans, workspace sharing, stage acceptance and delivery authorization. Record the source choice, supplements and adaptations in `docs/third-party-skills.md`.

Keep `skills/vibe/` limited to installed runtime content: `SKILL.md`, command references, required examples and helpers. Put repository documentation and source/version records in `docs/`, and evaluation cases and test runners in the root `evals/` directory.

Whenever introducing a new third-party repository as a source or reference for this project, download its installable skills into `references/<project>/`. Keep the content that `npx skills add` installs, including bundled references, examples and helpers; scope monorepos to the intended skills project. Keep full repository snapshots and Git history outside `references/`. Record the upstream repository URL, full commit SHA and installed skills in `references/README.md`, and update the source/version records in `docs/third-party-skills.md`.

Target projects supply their own code, test tools, credentials and environments. A project-local `verify-*` skill is an output of this workflow and can be reused when present. Validate changes using a copy of the packaged skill and a disposable target project.

Create disposable test repositories and real delivery rehearsals in `tests/cases/`. The parent repository ignores the entire `tests/` tree. Keep each case’s Git history, remotes and run evidence independent. Confirm the target repository with the user before publishing a rehearsal PR.
