# Project artifacts and traceability

Use the project's existing document location and names when they exist. Otherwise propose `docs/sdlc/` and the layout below, and confirm it with the SME before creating files. Create a document only when it has real content. A small enhancement can live in one delta specification plus the state file and decision register.

Starter templates are in [../templates/](../templates/). Copy one when you create that record; delete sections that do not apply.

## Default layout

| File | Contents | Owner skill |
| --- | --- | --- |
| `sdlc-state.md` | Resume checkpoint, working agreement, current revisions, next action | facilitate |
| `decision-register.md` | SME decisions (D1 to D10) and AI-delegated choices | facilitate |
| `01-vision.md` | Audience, problem, value, outcomes, boundaries | discover |
| `02-requirements.md` | Working draft, then approved baseline; acceptance criteria | requirements |
| `03-economics.md` | Cost and revenue scenarios, budget (only when triggered) | economics |
| `04-growth.md` | Positioning, funnel, onboarding, measurement (only when triggered) | growth |
| `05-design.md` | References, direction, flows, tokens, components, state matrix | design |
| `06-architecture.md` | Hosting brief, options, boundaries, data, integrations, test strategy | architecture |
| `07-security.md` | Threat notes, controls, findings, accepted risks | security |
| `08-plan.md` | Slices or phases, tasks, dependencies, demo points | plan |
| `09-verification.md` | Test evidence, review findings, QA runs, demo feedback, acceptance | tdd, review, qa, demo |
| `10-release.md` | Release packets, runbooks, incidents | sustain |
| `backlog.md` | Bugs and enhancements, tagged, with size, status and slice | demo, plan |
| `pages/` or `api/` | Page specs or API specs, one file each (when chosen) | design |

Each document starts with a header: status, scope, date, author, and the baseline ID and approval reference when one exists. In a document that mixes statuses, mark each section or row.

## Record IDs

| Prefix | Record | Template |
| --- | --- | --- |
| `DEC-###` | Decision | [decision-register.md](../templates/decision-register.md) |
| `REQ-###` / `AC-###` | Requirement and acceptance criterion | [requirements.md](../templates/requirements.md) |
| `REF-###` | Design reference | [design-reference.md](../templates/design-reference.md) |
| `TASK-###` | Task | [task.md](../templates/task.md) |
| `TEST-###` | Test evidence | [test-evidence.md](../templates/test-evidence.md) |
| `REV-###` | Review | [review.md](../templates/review.md) |
| `QA-###` / `RUN-###` | QA case and run | [qa-case.md](../templates/qa-case.md) |
| `DEMO-###` | Demo and acceptance | [demo.md](../templates/demo.md) |
| `SEC-###` | Security finding | [review.md](../templates/review.md) |
| `DBG-###` | Debug investigation | [debug.md](../templates/debug.md) |
| `REL-###` / `INC-###` | Release and incident | [release.md](../templates/release.md) |
| `CR-###` / `BUG-###` | Change request and bug | [change-request.md](../templates/change-request.md) |
| `PAGE-###` | Page spec | [page-spec.md](../templates/page-spec.md) |
| `API-###` | API spec | [api-spec.md](../templates/api-spec.md) |

IDs never change once assigned. Retired requirements keep a tombstone row that points to what superseded them.

## Traceability chain

`source → DEC/REQ → AC → design/architecture → TASK → TEST/REV/QA/DEMO → REL`

Explain any requirement with no task, and any task with no requirement. A future tracker adapter stores external IDs against these local IDs; it never replaces the approved baseline.

## Execution receipts

For each task, record the starting and ending revision (commit or diff fingerprint), the agent that did the work, every changed file including untracked ones, where its report lives, review and QA dispositions, and the next action. On resume, reconcile these receipts with the repository instead of assuming the latest commit holds everything.

## Current-state documentation

When the SME asks to document an existing product, label each statement `observed` with its evidence and confidence, then ask the SME what should stay and what is wrong. Keep three things apart: what exists, what was intended, and what is now approved.
