Write a handoff document summarising the current conversation so a fresh agent can continue the work. For a local plan, save beside its index or at the project's designated handoff location. For a tracker plan, use its configured handoff/checkpoint location; a local checkpoint is allowed but points to the remote authority and is a dated recovery record. For standalone work, use the requested location or OS temporary directory. Return the readable absolute path or tracker locator.

Start the document with the date and time you wrote it. Tell the next agent that every claim was true then but may have moved on, and to check any state (branches, PRs, issues) before acting on it.

Include the next `$vibe` command or route, linking the plan and the package procedure it needs. Carry forward the user's explicit delegation preference for unfinished work. Recheck worker availability and ownership on resume. The next session can use this installed package alone.

Reference existing artifacts by path or URL. Link the decisions in force and flag unresolved choices and what each blocks. For [Wayfinder](wayfinder.md#continue-a-map), point to the map, current question, ownership and relevant evidence. Recheck eligibility on resume.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

For plan execution, first read and update the [authoritative progress](progress.md). Include its locators, checkout, original review base, uncommitted paths, evidence links, pending observations and next action. Reference current task, acceptance and review records rather than copying their mutable tables. Preserve storage overrides, repair scope, failed attempts and remaining budget separately from delivery authorization, publication holds and remote state. If a progress write failed, keep the dated observation and required reconciliation explicit. Settle active assignments before returning the handoff. A handoff-only request ends after the locator is returned.
