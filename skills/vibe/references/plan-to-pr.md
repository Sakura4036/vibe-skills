# Deliver an accepted plan to a PR

Use this route inside `implement` when the user asks to carry a plan through opening a PR. That request covers scoped commits, pushing the delivery branch and opening or updating its PR. Carry forward any narrower instructions, including a confirmation before publication. A draft description, a hypothetical PR or an ordinary plan run uses its own requested scope.

## Before dispatch

Read the accepted spec, plan and repository instructions. Identify the intended host, base repository and branch, source repository and delivery branch (including forks), starting revision and pre-existing edits. Use the project’s defaults when unambiguous. Work on a dedicated delivery branch in the current checkout, keeping unrelated work outside the candidate. Resolve ambiguity about the destination before writing to any remote.

Check the channels this plan will actually use. Can the relevant test runner or browser start against an isolated target with its dependencies? Is the critical user journey executable? Can a fresh reviewer run it? Inspect the configured Git remote, authenticated forge identity, visible base and available access for pushing the branch and opening a PR using read-only checks where supported. Record any permission that can only be confirmed at publication. Declare one delivery-record location in the plan's [authority map](progress.md), local or tracker: endpoint, authorization and holds, base, source branch, review base, acceptance commands and blockers. Handoffs point to that record. Resolve missing prerequisites before dependent work. If publication is on hold, proceed locally and pause at the hold. On confirmation or resumption, check the actual destination and base again. A different base can change the diff and invalidate an earlier review.

Use [stage dispatch and combined acceptance](implement-plan.md#dispatch-the-current-stage) with [bounded recovery](recovery.md). Confirm any publication hold again before remote writes.

## Review the candidate

After stages pass, assemble only the agreed changes into commits on the delivery branch. Inspect the full proposed PR diff against the intended base, including any pre-existing branch commits. Reconcile that diff with the authorized scope. Record the full candidate commit ID. Ensure the reviewed build and checks actually use that commit's contents, including relevant untracked files, generated assets and dependencies. When local changes could affect the result, verify a clean export or disposable build of the candidate.

Give a fresh reviewer the spec, plan, base and candidate, scoped diff and project verification instructions. Have it independently [replay critical behavior](verification.md#independent-replay) with fresh state, even if the project documents the journey directly instead of in a skill. Record the review verdict and the candidate ID alongside the evidence. Resolve findings through the implementer and reviewer. A changed commit needs a review disposition on the new ID and new evidence for affected checks. Keep the evidence outside the candidate when attaching it would create another commit.

## Hand over the PR

1. Check any outstanding publication hold and [reconcile current decisions with acceptance](progress.md#resume-and-older-plans). Push the reviewed commit to the authorized source branch. Query the forge for an existing open PR from that source into the agreed base. Reuse a matching PR. Inspect any conflicting one before changing it. After a timeout or interruption, query remote state before retrying publication.
2. Include the scope, consequential choices, full reviewed commit ID, acceptance actions, expected and observed results, reviewer verdict, and relevant remaining checks in the PR body. Provide enough evidence in the PR itself to judge the result. For decisions, traces and screenshots link authorized locations the reviewer can open. A workstation path is useful in a local handoff only.
3. Read the open PR back from the forge. Check its URL, base repository and branch, source repository and branch, actual head commit ID, and the evidence visible in the PR. Compare its head with the ID **recorded in the independent review**. A successful push alone cannot establish the PR target or reviewed version. For GitHub, the PR API exposes `base.repo.full_name`, `base.ref`, `head.repo.full_name`, `head.ref`, `head.sha`, `state`, `html_url` and `body`. Use the corresponding fields on other hosts.
4. On a mismatch, preserve the review record, inspect the remote change and withhold handover. Never overwrite unknown commits to restore a match. Reconcile the delivery scope, review the actual candidate, update the PR and repeat readback. If publication succeeded but readback is unavailable, checkpoint the pending observation. After publication or on resumption, [locate the existing PR and reconcile its current CI gates](pr-ci-resume.md) before final handover. Return the verified URL, base, head, evidence and check status once they agree. Leave the PR open for human review unless merge is explicitly authorized. Deployment requires separate authorization.

## Authorized merge

Immediately before each explicitly authorized merge, re-read the PR identity, target, base, head, [accepted scope](progress.md#resume-and-older-plans), approvals and [required checks](pr-ci-resume.md#decide-which-checks-count). Require a passed independent review of the current candidate, all applicable gates passed on the matching revisions, and no outstanding hold. On drift, stop that merge and reconcile the new diff, reviewer disposition and checks. Missing evidence remains pending. Use normal branch protections and an expected-head condition where available. Never force or bypass a gate.

### After the merge

For each target, read back the hosted result and actual target revision. Check that the integrated change corresponds to the reviewed candidate under the chosen merge strategy. Account for later commits. After an ambiguous response inspect remote state before retrying. Report missing or divergent results and hold dependent actions.

Reconcile the agreed task list against [verified progress](progress.md#meaning-of-completion) and live tracker states, including tasks without automatic links. Close only verified items within the user's closure authorization. Keep unresolved work visible and create follow-ups only when authorized. Verify resulting states and links. Report merged changes, outstanding checks, ticket status and deployment separately. Clean up only resources owned by this run and preserve evidence.
