# Maintain a verify skill

A check keeps passing while it describes code that no longer exists. That stale pass is the dangerous case, because it looks like a proof. This branch brings a project's verify skills back in line after merges, refactors, or edits that skipped them.

## Outcomes

Give each check one or two of these, and say which:

- **in sync**: nothing since the sync commit changes what the check describes, and it passes.
- **updated**: the code changed, the model now describes the new code, and the check passes.
- **bug**: the model describes the current code, and the code breaks the property. An updated check can also be a bug.
- **blocked**: the check could not be brought in line or could not run. Say exactly why.

Edit only the verification: models, harnesses, property files, and the verify skill. Keep the property as stated when it fails on current code. That failure is a finding.

## Pass

1. **Find the checks.** Look for project skills that run a model checker, prover, or verifier against named code, or take the one the user named. For each check, record the property, covered code, bounds, command, and sync commit. If no sync commit is recorded, use the last commit that touched the verification files and say so. If no verify skill exists, go back to the new-check branch in [SKILL.md](SKILL.md).

2. **Run it as it is**, before changing anything, and record the result. A pass here only shows that the old description still holds.

3. **Read every change to covered code** from the sync commit to `HEAD`, including the commit messages. Follow covered functions that were renamed, split, or moved, and new code that writes the guarded state. Classify each change:
   - **No effect**: nothing the model describes changed. Check this against the model, not the commit message.
   - **Shape changed**: one step became two, a branch appeared or disappeared, a check moved, a new path reaches the guarded state, or a value range changed. The model must change.
   - **Promise changed on purpose**: a doc comment, test, changelog, or commit message says the behavior is meant to change. The property changes, and you cite that evidence.
   - **Promise may be broken**: the code changed and nothing says the promise did. Treat a later failure as a bug candidate.

4. **Update from the code before rerunning.** Each changed part of the model again points to code a reviewer can open, with atomicity matching the code. Change a property only for a promise that changed on purpose, and record the old wording, the new wording, and the evidence. Keep the bounds unless the change makes them wrong, and report any reduction.

5. **Rerun and judge.**
   - **Pass**: break the new code the way the property guards against and confirm the check goes red, then restore it.
   - **Fail**: replay the counterexample against the real code step by step. A step that cannot happen means the model is wrong, so fix it and say what was wrong. If every step happens, it is a bug. Name the commit that introduced it.

6. **Update the verify skill**: coverage, commands, bounds, assumptions, and the sync commit, set to the commit you checked. Leave the sync commit unchanged for a blocked check. Follow the verify skill once as the next agent would.

## Report

For each check, give its outcome, the commits you read, each model or property change with its reason, the rerun result, and the break that showed the check can still fail. Give each bug as numbered steps in the code's words, with the harm and the introducing commit. Say outright which failures were drift and which were bugs, and call out any check whose earlier pass was on a stale description. List covered-area code the check still misses.

Commit verification updates separately from any product fix.
