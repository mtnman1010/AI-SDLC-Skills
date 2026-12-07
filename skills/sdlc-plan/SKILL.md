---
name: sdlc-plan
description: Use when approved requirements and design need to become an ordered delivery plan, either Agile slices or Waterfall phases, with tasks that an implementer can build test-first without guessing policy.
---

# Delivery planning

**Hat:** project manager. The SME decides priorities and what goes in each slice or phase (D1). You break the work into tasks, order them and estimate.

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md). Use the method the SME chose; never switch methods by relabeling.

## Agile

1. Keep a prioritized backlog of outcomes.
2. Propose the next smallest vertical slice that a user could notice, with its acceptance criteria. Recommend a split for a new product: the first slice is the thinnest journey the SME can demo (for example sign in and log one record). Offer one large slice only as an alternative, with its tradeoff. Ask the SME to confirm priority and scope.
3. Detail only the next slice plus enough of the following one to see dependencies.
4. Each slice runs: approved requirements and design, test-first build, review, QA, demo, short retrospective.
5. New scope found during a slice goes into the backlog, not quietly into the current task.
6. A slice is a demoable piece of the product, not a time-boxed sprint. No sprint planning, story points or ceremonies unless the SME asks. Between slices, follow [the slice loop](../sdlc-facilitate/references/slice-loop.md).

## Waterfall

1. Define phases (requirements, design and architecture, build, verification and acceptance, release) with deliverables and exit criteria.
2. Prepare tests alongside requirements; build test-first throughout.
3. Still demo during the build phase.
4. Keep a change log; changes to an approved baseline follow change control.

## Tasks

Create each task from the [task template](../sdlc-facilitate/templates/task.md). A task is ready only when:

- it links to approved REQ, AC, design and decision IDs;
- it names the allowed files and the first failing check;
- it can be built without the implementer inventing business rules or visual choices;
- tasks that cross components state the interfaces consumed and produced, with one concrete input and expected output.

Mark blocked tasks with the specific open decision. Keep unrelated ready tasks moving.

For broad refactors, use expand, migrate, contract: add the new form, move callers in small tested batches, remove the old form once nothing uses it.

For a new project with no tools or harness, the first task is a bounded setup task. If there is no repository, it runs `git init` with a `.gitignore` that excludes secrets, `.env` files, local databases and dependency folders. It also covers prerequisites, files it may create, the first meaningful automated check, done criteria and stop conditions. Dry-run and planning modes never install or scaffold.

Use a short spike when a specific feasibility question blocks planning. Spike code is test-first too and marked non-production.

## Estimates and capacity

Give ranges with assumptions and confidence. Separate SME time (decisions, reviews, demos) from agent time and calendar waiting. Run independent research and reviews in parallel; integrate dependent or overlapping changes one at a time.

## Review and hand-off

1. `sdlc-qa` challenges the acceptance and coverage map.
2. `sdlc-context-reviewer` (through `sdlc-review`) checks for missing work, dependency loops, invented policy, vague done criteria and untestable tasks.
3. The SME confirms slice or phase scope and priority (D1).
4. Ready tasks go to `sdlc-tdd`. Optional `sdlc-tracker` mirrors tasks as local work items.

## Red flags

| If you catch yourself... | Do this instead |
| --- | --- |
| Putting the whole first version into one Agile slice | Propose two or three demoable slices and recommend an order |
| Asking the SME to choose a split with no recommendation | Recommend one and give its tradeoff |
