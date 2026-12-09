---
name: formal-verification
description: Check a property across every ordering or input with a model checker or code verifier, and keep that check in step with the code. Use for bugs that depend on the order of events (races, retries, leases, out-of-order messages), when asked to model-check or prove an invariant, or when code under an existing verify skill changed.
---

# Formal verification

A test checks the cases someone wrote. A model checker or verifier checks every case in a stated scope: every interleaving of steps in a model, every input up to a bound, or every input. Use it where a break harms users and tests rarely reach the breaking case: overlapping retries, a lease that expires mid-write, a state change that arrives out of order, an idempotency key that fails to dedupe.

Two branches:

- **New check**: follow the steps below.
- **Existing check** whose covered code changed since its sync commit: follow [maintain.md](maintain.md).

## 1. State the property

Write the property and the harm in one plain sentence each, in the repo's nouns. Example: "A paid email is sent at most once per application. Harm: a parent gets duplicate payment confirmations." Start from the area or bug the user named. Otherwise pick the promise whose break costs the most, not the one easiest to verify.

Done when both sentences exist and every code location the property touches is listed as `path:function`.

## 2. Pick the tool

Let the question choose:

- **Can events happen in a bad order?** Use TLA+ checked with TLC, over a small model of the design. This is the default in any language.
- **Does the code itself hold for every input** (overflow, memory safety, a data-structure invariant)? Use a verifier that runs on the code. For Rust that is Kani. Go and TypeScript have no mainstream one, so run property tests with generated inputs on the real code (`pgregory.net/rapid`, `fast-check`) rather than a hand model of the function.
- **Must it hold at every size, beyond any bound?** That needs a proof. Say so before starting, because it costs far more than the other two.

Prefer a tool the repo's developers can install and run at a pinned version. Tell the user which tool you chose and why.

## 3. Model true to the code

- Every variable and action in the model points to code a reviewer can open. Names come from the repo.
- Atomicity matches the code. A transaction, a lock-held section, or a single SQL statement is one step. Two `await`s or two queries are two steps.
- Keep constants small (two workers, two retries) and write the bounds down.

Keep a one-off model in the session scratchpad. A kept model lives beside its verify skill (step 6).

## 4. Prove the check can go red

Break the guarded behavior the way the property forbids, such as removing the check, reordering the steps, or dropping the lock. Confirm the check fails with a counterexample that matches the break, then restore. A check you have never seen fail proves nothing.

## 5. Replay each counterexample against the real code

When the check fails on the current code, replay the counterexample against the real code, one model step per code action, with a test, a script, or injected delays.

- Every step happens in the code: it is a **bug**. Report it.
- A step cannot happen in the code: the **model is wrong**. Fix the model, say what was wrong, and rerun.

Keep the property as stated, so a failure stays a finding. Change product code only when the user asks for the fix. When you arrived here from `diagnosing-bugs`, the replay is your Phase 1 loop.

## 6. Keep the check (ask first)

A one-off diagnosis can end at step 5. When the user wants the check kept, write a project-local skill at `.claude/skills/verify-<area>/SKILL.md` with the model or harness beside it. Its frontmatter description names the covered files so the next agent knows when it applies. The body holds:

- the property and harm sentences;
- **coverage**: the files and functions each check covers;
- the **sync commit**: the last commit at which the model was confirmed to describe the code, to be moved forward only after confirming it again;
- one command to run it, the pinned tool version, the bounds, the assumptions, and the expected runtime;
- how to tell a bug from a modeling error (step 5);
- a pointer to the `formal-verification` skill's maintain branch for changes that skipped the check.

Then follow the generated skill once, as a cold agent would, on a scratch change that breaks the property. It must catch the break. Drop the scratch change and confirm the check is back to its earlier result.

## Report

Say what you verified, with which tool and why, the bounds, and the result. Give each bug as numbered steps in the code's words, with the harm and the replay evidence. List what the check leaves out: a pass covers the model within its bounds, not the system.
