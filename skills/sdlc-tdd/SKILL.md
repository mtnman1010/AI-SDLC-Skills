---
name: sdlc-tdd
description: Use when building any approved task, fixing a bug, changing configuration, styling, migrations, scripts or generated code, or refactoring. Enforces observed red then green for changed behavior and pre/post passing checks for refactors.
---

# Test-first implementation

**Hat:** developer. Test strategy, tools and code structure are your decisions (delegated). Product behavior and visuals come from approved artifacts only.

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md) and, when designing checks, [test design](references/test-design.md). Record evidence with the [test evidence template](../sdlc-facilitate/templates/test-evidence.md).

## Before you start

Confirm the task is ready: approved REQ, AC and design IDs; no open business rule; allowed write paths; a test harness that runs. If a rule or visual choice is missing, stop and return the question to the facilitator. Do not guess.

No existing test suite is required. If checks or the harness are missing, set them up as part of the task. Do not backfill tests for untouched legacy code.

## The loop, one behavior at a time

1. **Pick** the smallest behavior a user or caller could observe. For a bug, reproduce it.
2. **Write the check first.** Assert the approved result at a real boundary (API, UI, database, CLI output). Use isolated data and control time, randomness and outside services.
3. **Red.** Run it and read the failure. Record command, output, revision. It must fail because the behavior is missing or wrong. These do **not** count as red: missing packages, syntax errors, a database that is down, an unrelated failing test, a test that always passes. Fix the setup and rerun.
4. **Green.** Write the smallest implementation that passes. Run the focused check and nearby regressions. Never weaken or delete a correct assertion to get green. If the test itself is wrong, explain why against the approved criteria and keep the history.
5. **Refactor** with checks green. Run integrated checks, types, build and lint. Stay in scope.
6. **Hand off** the diff, linked IDs, red and green evidence, regression results and known limits to `sdlc-review`. Passing tests are not SME acceptance.
7. **Commit** after the task passes review, with the task ID in the message, when the SME allowed local commits at intake. Pushing is a separate permission.

## Other kinds of change

| Change | First check |
| --- | --- |
| Behavior-preserving refactor | Passing checks on the affected outcomes **before** editing; the same assertions pass **after**. No manufactured red. If an assertion must change, the contract changed: treat it as new behavior. |
| Styling | A layout, interaction, accessibility or snapshot assertion against the **approved** design. Never auto-accept the new screenshot as the baseline. |
| Configuration or scripts | A failing smoke, schema, contract or build check. |
| Migration | Failing data invariants plus forward and recovery scenarios on disposable data. |
| API contract (no-UI product) | A failing contract test from the approved API spec: request, expected status, body and error shape. |
| Generated code | Tests on the generator's inputs and contract, then on the output's behavior. Not "the file exists". |
| Documentation or research | No executable check needed. |

Split mixed tasks: refactor evidence and red/green evidence are recorded separately.

## Harness and setup

Treat prerequisite checks, installing tools, scaffolding and the first product behavior as separate steps, each with real evidence. Solve harness problems yourself within the delegated scope. Bring them to the SME only when the fix needs a paid tool (D5), a system-wide install (D9), or when no automated check is possible (D7). Creating the first test is allowed; there is no "test the tests" chain.

## If code was written before the test

Say so. Where it is safe, set the untested implementation aside (stash or move only your own changes), write the check, see it fail, then reapply. Never fabricate a past red result or reset the worktree destructively. If isolation is unsafe, mark the task unverified and ask.

## After integration

Rerun affected checks and regressions on the integrated revision. Send unexplained failures to `sdlc-debug`. Changed intent goes back through requirements or design before more code.

## Red flags

| If you catch yourself... | Do this instead |
| --- | --- |
| "I'll add tests after, it's a small change" | Write the failing check now |
| Counting a connection error as red | Fix the environment, then get a real red |
| Editing the assertion so it passes | Check the approved criteria; fix the code |
| Asking the SME which test framework to use | Choose one and record it as delegated |
| Choosing a default for a missing business rule | Stop and return the question |
