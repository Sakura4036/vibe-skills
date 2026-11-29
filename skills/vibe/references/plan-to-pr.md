# Deliver an accepted plan to a PR

Use this route inside `implement` when the user asks to carry a plan through opening a PR. That request covers scoped commits, pushing the delivery branch and opening or updating its PR. Carry forward any narrower instructions, including a confirmation before publication. A draft description, a hypothetical PR or an ordinary plan run uses its own requested scope.

## Before dispatch

Read the accepted spec, plan and repository instructions. Identify the intended host, base repository and branch, source repository and delivery branch (including forks), starting revision and pre-existing edits. Use the project’s defaults when unambiguous. Work on a dedicated delivery branch in the current checkout, keeping unrelated work outside the candidate. Resolve ambiguity about the destination before writing to any remote.

Check the channels this plan will actually use. Can the relevant test runner or browser start against an isolated target with its dependencies? Is the critical user journey executable? Can a fresh reviewer run it? Inspect the configured Git remote, authenticated forge identity, visible base and available access for pushing the branch and opening a PR using read-only checks where supported. Record any permission that can only be confirmed at publication. Declare one delivery-record location in the plan's [authority map](progress.md), local or tracker: endpoint, authorization and holds, base, source branch, review base, acceptance commands and blockers. Handoffs point to that record. Resolve missing prerequisites before dependent work. If publication is on hold, proceed locally and pause at the hold. On confirmation or resumption, check the actual destination and base again. A different base can change the diff and invalidate an earlier review.

Use the [ordinary stage dispatch and acceptance checks](implement-plan.md#dispatch-the-current-stage). The following recovery behavior applies only to this delivery route.

## Recover a stage

- **PASS.** Record evidence and checkboxes from the combined work at their progress authority, then mark the stage accepted and advance once every required task and item passes.
- **FAIL.** Preserve the first mismatch and unchecked criterion. When the expected behavior is settled, assign the defect, request a focused regression check and repeat the failed acceptance on the combined result. Reopen invalidated task, stage or review results. Keep later stages waiting.
- **BLOCKED.** Record the missing prerequisite and next action at the authority. Try a recovery within existing authorization, such as restarting the owned service or repairing a stale driver, then rerun from a known state. Record failure and recovery separately.

Escalate when a spec decision, credentials, permission or an unavailable environment needs the user, or when the same failure recurs without a new diagnosis. Return the expected behavior, observations, attempts, evidence and the exact decision or resource needed. Resume at that item. Keep the agreed assertion intact.

## Review the candidate

After stages pass, assemble only the agreed changes into commits on the delivery branch. Inspect the full proposed PR diff against the intended base, including any pre-existing branch commits. Reconcile that diff with the authorized scope. Record the full candidate commit ID. Ensure the reviewed build and checks actually use that commit's contents, including relevant untracked files, generated assets and dependencies. When local changes could affect the result, verify a clean export or disposable build of the candidate.

Give a fresh reviewer the spec, plan, base and candidate, scoped diff and project verification instructions. Have it independently [replay critical behavior](verification.md#independent-replay) with fresh state, even if the project documents the journey directly instead of in a skill. Record the review verdict and the candidate ID alongside the evidence. Resolve findings through the implementer and reviewer. A changed commit needs a review disposition on the new ID and new evidence for affected checks. Keep the evidence outside the candidate when attaching it would create another commit.

## Hand over the PR

1. Check any outstanding publication hold. Push the reviewed commit to the authorized source branch. Query the forge for an existing open PR from that source into the agreed base. Reuse a matching PR. Inspect any conflicting one before changing it. After a timeout or interruption, query remote state before retrying publication.
2. Include the scope, full reviewed commit ID, acceptance actions, expected and observed results, reviewer verdict, and relevant remaining checks in the PR body. Provide enough evidence in the PR itself to judge the result. For supporting traces or screenshots use an authorized location the reviewer can open, and check accessibility. A workstation path is useful in a local handoff only.
3. Read the open PR back from the forge. Check its URL, base repository and branch, source repository and branch, actual head commit ID, and the evidence visible in the PR. Compare its head with the ID **recorded in the independent review**. A successful push alone cannot establish the PR target or reviewed version. For GitHub, the PR API exposes `base.repo.full_name`, `base.ref`, `head.repo.full_name`, `head.ref`, `head.sha`, `state`, `html_url` and `body`. Use the corresponding fields on other hosts.
4. On a mismatch, preserve the review record, inspect the remote change and withhold handover. Never overwrite unknown commits to restore a match. Reconcile the delivery scope, review the actual candidate, update the PR and repeat readback. If publication succeeded but readback is unavailable, checkpoint the pending observation. After publication or on resumption, [locate the existing PR and reconcile its current CI gates](pr-ci-resume.md) before final handover. Return the verified URL, base, head, evidence and check status once they agree. Leave the PR open for human review. Merge and deployment require their own explicit instructions.
