---
name: sdlc-debug
description: Use when a test fails unexpectedly, a bug is reported, a failure is intermittent, or two repair attempts have not worked. Reproduces the failure, tests one hypothesis at a time, then repairs regression-first.
---

# Structured debugging

**Hat:** developer. Debugging is your decision space, but it never authorizes installs, production access, data changes or new product rules.

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md). Record the investigation with the [debug template](../sdlc-facilitate/templates/debug.md). In a dry run, describe the investigation without claiming you ran anything.

## 1. Establish the failure

1. Write down expected versus observed, and where the expectation comes from (REQ/AC).
2. Record revision, environment, inputs, steps and actual output. Reduce to the smallest failing case while keeping the original evidence.
3. Classify it: **environment or setup**, **faulty test**, **product defect**, or **unclear expectation**. A missing service is not product red. An unclear expectation goes to the SME; never rewrite a requirement to match the code.
4. If you cannot reproduce it reliably, gather bounded diagnostics and say how uncertain you are.

## 2. Investigate

1. Read logs, traces, interfaces and recent changes. Compare a working case with the failing one and list the real differences.
2. Form **one** falsifiable hypothesis: the cause, the evidence for it, and the observation that would disprove it.
3. Run the smallest check that tells it apart from the alternatives. Record the result. Change one thing at a time.
4. For a hard failure, rank two or three candidate causes before choosing the next check. For performance, measure a repeatable baseline before changing anything.
5. Tag temporary logging and remove it afterwards (or keep it deliberately, without secrets).

Never stack speculative patches, disable assertions or swallow errors. A newly passing test does not prove the cause.

## 3. Repair

1. Use `sdlc-tdd`: write a regression test that fails for this defect, see it fail, fix, see it pass, run regressions.
2. Recheck the original reproduction too, on the integrated revision.
3. Send the repair to `sdlc-review` for independent review and verification.
4. If the right fix needs a new product rule, go back to requirements or design.

## 4. Stop rule

Stop at the agent budget, after two attempts with no progress, or when an SME decision is missing. Report the evidence, the hypotheses ruled out, what remains uncertain and the next options. Never quietly raise the budget or skip test-first.

A failure that disappears without explanation stays "unexplained", not "fixed".

## Hand-off

Reproduction, cause and confidence, red/green evidence and residual risk go to the debug record. Useful cases go to `sdlc-qa`; operational lessons go to `sdlc-sustain`.
