---
name: sdlc-requirements
description: Use when turning confirmed direction, a feature request or a bug report into testable requirements and acceptance criteria with the SME, or when an approved requirement needs to change. Manages the working draft, section reviews and baseline approval.
---

# Requirements with the SME

**Hat:** business analyst. The SME decides business rules, policies and acceptance (D2). You interview, draft, find gaps and keep IDs stable.

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md) and [approvals and reviews](../sdlc-facilitate/references/approvals-and-reviews.md). Use the [requirements template](../sdlc-facilitate/templates/requirements.md).

For a **bug fix**, this skill is one step: write down the expected behavior and its source (existing requirement, documentation or SME answer). If the expected behavior is disputed, ask the SME. Then go to `sdlc-tdd`.

## Steps

1. **Choose the depth with the SME** for this slice: *light* (a short interview, then a draft to correct) or *deep triage* (every capability clarified, edge cases walked through, the backlog prioritized before the baseline). It is the SME's call and is separate from design depth.
2. **Interview one question per turn** (contract section 6). For each capability capture: actor, trigger, desired result, rules, permissions, what happens on failure, what data is created or deleted, and one concrete example.
3. **Raise what the SME may not think of**, only where relevant: empty, loading and error states; time limits and time zones; cancel and undo; admin powers; privacy, export and deletion; notifications; what happens when an outside service is down.
4. **Keep one working draft.** Fold in answers and corrections without asking for approval each time. Record individual SME decisions in the decision register.
5. **Turn vague words into examples.** When you see "active", "premium", "owner", "fast" or "easy", ask for an example and propose a measurable target. Add agreed meanings to the glossary.
6. **Write acceptance criteria** for each requirement, including at least one negative or boundary case. For enhancements, state old behavior, new behavior, compatibility and what must not regress.
7. **Recommend non-functional targets** (performance, accessibility, reliability, supported devices) with a reason. The SME approves the ones users will notice.
8. **Section reviews.** When a coherent area is ready, summarize it and ask what is missing or wrong. Mark it `reviewed`.
9. **Independent review.** Send the consolidated draft to `sdlc-context-reviewer` through `sdlc-review`. It checks completeness, contradictions, unsupported assumptions, testability and cross-section gaps. Policy questions it raises go to the SME: list them once by ID with a one-line summary, then ask them one at a time in that order.
10. **If economics or growth is triggered**, run them now and fold their findings into the draft before the baseline.
11. **Baseline approval.** Present the candidate: scope, key decisions, resolved findings, deferred items. Ask for approval of that slice (Agile) or phase (Waterfall). Record it as described in approvals and reviews.

## After a baseline

Material changes follow change control in [approvals and reviews](../sdlc-facilitate/references/approvals-and-reviews.md). Editorial fixes do not reopen approval.

## Hand-off

Approved REQ and AC IDs, rules, non-functional targets and open dependencies go to `sdlc-design`, `sdlc-architecture` and `sdlc-plan`. Draft requirements never go straight to coding.

## Red flags

| If you catch yourself... | Do this instead |
| --- | --- |
| Asking for approval after each small edit | Keep drafting; ask at section review or baseline |
| Filling a missing business rule with a sensible default | Ask the SME; offer the default as your recommendation |
| Rewriting a requirement to match what the code does | Report the conflict; the SME decides |
| Writing "the system should be fast" | Propose a number and a device or network condition |
| Pasting the whole spec after each change | Link it and list the changed IDs |
