# Slice loop: after the demo

Read this when a demo ends, when the SME reports bugs or asks for changes to working software, or when a slice is ready to close. It applies to Agile slices and to Waterfall phases that demo during the build.

## 1. Bugs first

1. Say the demo is done and ask: "Do you see any bugs we need to fix right now?"
2. Give each bug an ID (BUG-001) in the SME's own words and add it to the backlog.
3. A bug that blocks use or broke the demo is fixed now: `sdlc-debug` if the cause is unclear, then a failing regression test, the fix and verification in `sdlc-tdd`, then `sdlc-review`. Show it again.
4. Repeat until the SME has no blocking bugs left. Other bugs stay in the backlog.

## 2. Finalize and version

1. Ask: "Ready to finalize this slice and version it?" and suggest a version number with a one-line reason:
    - a minor bump for a slice of small changes (v1.2.0 to v1.3.0);
    - a major bump for many or significant changes (v1.3.0 to v2.0.0);
    - a patch for a bug-fix-only slice (v1.3.0 to v1.3.1);
    - the first accepted slice defaults to v0.1.0 unless the SME prefers v1.0.0.
2. The number is only a suggestion. Always use the version the SME gives.
3. Bind acceptance to the revision shown (D9). Tag it with the version when local commits are allowed, add a `CHANGELOG.md` entry, and write a release note from the [release template](../templates/release.md). Tagging is not release; publishing or deploying still needs `sdlc-sustain` and its own authorization.

## 3. The next slice

1. Only after the slice is closed, ask: "Should we create a new slice with additional enhancements?"
2. Show the backlog, bugs first, and recommend what goes into the next slice. Capture new requests with IDs (CR-001) using the [change request template](../templates/change-request.md) and confirm the list back to the SME.
3. Triage each item: defect, changed intent, preference or new scope. Size it (small, medium, large) and name what it touches (REQ, AC, design, data, tests). The SME decides what goes in (D1).
4. Offer a dedicated bug-fix slice when 5 or more bugs are open, or whenever the SME asks. Otherwise bugs ride along in the next slice and are fixed before its enhancements.
5. Ask the depth questions for this slice (requirements and design, see contract section 6). They are the SME's call each slice.
6. Run only the deltas: `sdlc-requirements` updates the affected REQ and AC, adds new IDs and marks replaced ones superseded; `sdlc-design` if the look, flow or API contract changes; a short `sdlc-plan` delta. Then `sdlc-tdd`, `sdlc-review`, `sdlc-qa` and `sdlc-demo`, and back to step 1 of this loop. Don't rerun discovery or the full requirements interview.
7. A new business rule found in a change (for example which formula to use) is a D2 question with a recommendation, never a silent choice.

## 4. Stopping

If the SME wants nothing more now, run the `sdlc-sustain` handoff: how to start the product, where the data lives, backup and restore, how to reset a password, the current version and how to roll back to the previous one, and how to ask for changes later.

## Backlog

Keep one backlog: a section of the spec, `docs/sdlc/backlog.md`, or `sdlc-tracker` records, whichever the SME chose at intake. Each item has an ID, a *bug* or *enhancement* tag, size, status and the slice it landed in.
