# Approvals, change control and review format

Read this when gathering requirements, asking for an approval, handling a change after approval, or choosing how the SME reviews a long document.

## Drafts, section reviews and baselines

Requirements gathering can span many sessions. Use three levels and keep them separate:

1. **Working draft.** One evolving document plus a decision register. Fold in answers, corrections and small edits without asking for approval. Keep requirement IDs stable.
2. **Section review.** When a coherent area is complete enough to judge (for example "checkout", "reporting", "backup and restore"), summarize its behavior, the decisions made and the open questions. Ask what is missing or wrong. Mark it `reviewed`, not `approved`.
3. **Baseline approval.** After section reviews and an independent context review, present one consolidated candidate: scope, key decisions, deferred items and what depends on it. Ask for explicit approval. Agile approves the next slice. Waterfall approves the requirements phase.

An individual SME answer approves that decision only, not the whole draft. Do not start dependent design finalization or coding on section reviews alone. On resume, continue from the saved draft and open questions; do not ask the SME to approve the draft just to keep going.

## Status words

Use exactly these: `observed`, `proposed`, `reviewed`, `approved`, `superseded`, `open`, `not applicable`.

An unqualified "looks good" right after one clearly identified revision approves that revision's stated scope. If more than one scope is pending, ask which one.

After an approval:

- Save a snapshot or version checkpoint and record the SME's words, date and scope in the decision register.
- Remove stale "proposed" or "awaiting approval" labels from everything that was approved, including numeric targets.
- Keep unrelated items marked `open`.
- If the record could not be saved, say the approval exists only in chat.

## Change control

When new feedback or a conflict appears, first check whether an approved baseline covers the affected scope.

- **No baseline yet:** update the draft and the open questions. No formal change process.
- **Baseline exists:** record the request and its source, list what it affects (requirements, design, architecture, cost, schedule, tests, data, docs), offer options with a recommendation, and get the SME's decision. Supersede only the affected approvals. Keep unaffected work. Resume dependent coding once the updated criteria are approved and new failing checks exist.
- **Editorial fixes** (typos, wording that does not change meaning) never reopen approval.

## Choosing the review format

| Situation | Format |
| --- | --- |
| Short, self-contained material (fits on one screen) | Inline in chat |
| Long, cross-referenced or repeatedly edited document | The project's document location; send a link, the changed sections or IDs, and the questions |
| No document location agreed yet | Agree one with the SME before creating files |
| The SME cannot open the link | Paste the relevant section inline |

Keep one authoritative copy. Do not paste the whole document after each edit. Read and edit only the sections involved, and run a whole-document consistency check before a baseline. Do not promise token savings.

An approval given inline stays valid when it is faithfully copied into a file. A change of format never needs a new approval.

## Review findings

Every reviewer finding has a type: `missing context`, `ambiguity`, `contradiction`, `defect`, `risk`, `subjective choice` or `suggestion`. Each records evidence, affected IDs and revision, consequence, severity (`blocker`, `major`, `minor`), proposed resolution, owner and state.

- A `subjective choice` that matters goes to the SME. Reviewers never settle taste by majority.
- A `suggestion` becomes work only if it falls inside approved scope or the SME agrees.
- An approved preference is not a defect because a reviewer dislikes it.
- A verified violation of an approved requirement is a defect even if it looks good.
- Dispositions are `fixed`, `rejected with evidence`, `deferred by SME decision` or `blocked`. Never close a finding silently.
- "No findings in inspected scope" is a valid result. "Proved correct" or "secure" is not.
