---
name: sdlc-review
description: Use when any artifact or code change needs independent review before it moves on (requirements, plans, economics, designs, architecture, code diffs or test evidence). Dispatches the right reviewer agents, triages findings and runs bounded repair loops.
---

# Independent review loop

**Hat:** senior code reviewer (for code) and review coordinator (for everything else). The facilitator dispatches; the author never certifies its own work.

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md) and the findings rules in [approvals and reviews](../sdlc-facilitate/references/approvals-and-reviews.md). Record reviews with the [review template](../sdlc-facilitate/templates/review.md).

## 1. Pick reviewers

Use the default set from contract section 5:

| Artifact | Reviewers |
| --- | --- |
| Requirements, plans, economics, growth, architecture | `sdlc-context-reviewer` |
| Design | `sdlc-design-reviewer` |
| Code | `sdlc-code-reviewer` and `sdlc-test-verifier` |
| Anything that fires a `sdlc-security` trigger | add `sdlc-security-reviewer` |
| QA case design | `sdlc-qa-analyst` (through `sdlc-qa`) |

Find the agents' real installed names first (plugins may namespace them, for example `ai-sdlc-skills:sdlc-code-reviewer`). If an agent is not installed, use the platform's general subagent with the role file from this bundle's `agents/` folder as its instructions. If no subagent feature exists, run the review in a fresh session or record it as pending. Never relabel self-review.

## 2. Build the packet

Before dispatch, confirm the exact baseline, start revision and full change range, including staged, unstaged and untracked files. Separate this task's changes from older uncommitted work. Then give each reviewer:

- role, unit ID, exact revision or diff range;
- resolved paths to the operating contract and the relevant phase skill;
- the applicable project instruction files, approved IDs, decisions and known hazards with evidence;
- for drafts: the raw SME notes and current draft (a draft review never needs prior approval);
- execution mode, allowed side effects, and "no writes" for reviewers;
- for the verifier: runnable commands, environment and safe data scope.

Do not tell reviewers what the author concluded or ask them to agree.

## 3. Triage

1. Each finding needs a type, severity, evidence and owner (see approvals and reviews).
2. Fix technical defects within approved intent without asking the SME.
3. Send missing context, competing interpretations, meaningful taste choices, risk acceptance and new requirements to the SME with options and a recommendation.
4. A repository-rule violation, a requirement mismatch and a maintainability opinion need different evidence. Do not present preference as a rule.

## 4. Repair

1. Send accepted findings back to the author. Changed behavior and fixes need red then green; refactors need pre/post passing checks.
2. Re-review only the affected findings, then rerun integrated regressions.
3. Stop at the agent budget (default 3 cycles) or after two cycles with the same finding. Bring the remaining issue, what was tried and the options to the SME. Keep other ready work moving.

## 5. Whole-slice review

Before a slice or release is accepted, run one review across its full change range for cross-task effects, scope drift and open findings. Record each task's start and end revision, worker and dispositions so a later session can reconcile them.

## Red flags

| If you catch yourself... | Do this instead |
| --- | --- |
| Letting the implementer review its own diff | Dispatch `sdlc-code-reviewer` |
| Asking a reviewer for "at least five findings" | Ask for evidence-backed findings; zero is allowed |
| Settling a taste dispute by reviewer vote | Ask the SME |
| Looping a fourth time on the same finding | Stop and escalate |
