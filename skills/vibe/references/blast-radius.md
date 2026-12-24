# Blast radius

Find what a change breaks somewhere else, before it ships. Use for "blast radius of X", "what could this break", or a small diff you don't trust yet. The scope is the change the user names, otherwise the branch diff from its merge base plus staged, unstaged and new files. A planned change works too: assess the described edit against the current code.

Listing the callers is not the job. Grep finds those in a second. The job is the breakage grep won't show.

Report only. Leave the change, project files and shared data as they are. Put proof scripts in a temporary directory and run them against isolated data. Fix or commit something only when the user asks.

## Don't trust your own writeup

A writeup that sounds right reads as convincing whether or not it's true. Find the one or two facts the change's safety depends on and prove them by running code. Take each as far down this list as is cheap, and say where it stopped.

1. You said so. Worthless on its own.
2. You pointed at the line: a real `file:line`, or the library's own source.
3. You showed the bad case can't happen. You walked the failure step by step and it doesn't reach.
4. You ran it. A script or test calls the real code and fails loudly if you're wrong.
5. You reproduced it in the running app.

Step 4 is usually one small script that imports the same library version the app ships and calls the exact function in question.

## Steps

1. **Read the change.** Cover the diff, its commits and any PR, the symbols it adds, changes and deletes, and what now behaves differently, including what the diff doesn't spell out.
2. **Find the one fact it's safe because of.** Most risky-looking changes are safe because of a single fact, like "this call only drops already-dead cache entries". If it holds, most risky cases clear at once. Spend the time here, not on a long list of maybes.
3. **Look where grep stops.** Read the source of the library being called, at its pinned version and with any local patch. Work out when things run: microtasks, unmount, teardown, retries. Follow what a symbol search misses: the JSON an API returns, a DB column, a wire format, another language reading the same bytes, a feature flag, code three hops downstream.
4. **Be honest about each risk.** Give it a real likelihood and a real cost. Keep confirmed risks apart from ones checked and cleared. Cite a real `file:line`. A search that finds nothing is still an answer. Never make up a caller or an API.
5. **Prove the one fact.** Write a script or test that runs the real code, run it, and paste what happened. Show that it can fail, for example by feeding it the bad case. If it can't run here, say what blocked it and mark the fact unproven.
6. **For a big or wide change**, ask fresh reviewers the same question independently under the [delegation rules](../SKILL.md#delegation), on different models when the host offers them. Merge the answers and check each claim yourself. Without subagents, make a second pass that starts from the consumers instead of the diff.

## What to hand back

- **What it does.** What changed, including the part that isn't obvious.
- **The one fact it's safe because of.** State it, the step it reached and the proof, or write **unproven**. If the proof disproves it, lead with that.
- **Risks.** For each: how it breaks, the `file:line`, how likely, how bad and how to check. Paste the proof for the ones that matter.
- **Cleared.** What you checked and why it's fine.
- **Before you merge.** The cheapest test or repro that catches the real bug, including the script you wrote.

Keep it [plain](unslop.md) and strip private data before it goes anywhere public.
