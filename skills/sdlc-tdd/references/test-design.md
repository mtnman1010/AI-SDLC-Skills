# Test design at observable boundaries

Use this guide when choosing checks, preparing a task's first red, or reviewing test quality. It complements the strict loop; it does not grant new approval or execution authority.

## Choose a test strategy, then design cases

Map each in-scope requirement/acceptance criterion to the public boundary where its outcome can be observed: an application operation, API, database contract, UI journey, generated artifact, migration or system integration. Include the authoritative expected result, highest-risk negative/boundary cases, environment/data needs and why the chosen level is meaningful. Test strategy is a delegated AI decision: record the choice and its reason, and escalate only when it would need a paid tool or leave a behavior without any automated check. Do not reopen approved policy merely to write a test.

Use independent QA to challenge this mapping from the approved baseline rather than copying the implementer's cases. Gaps become cases, open policy questions or explicit unsupported scope—not silently invented requirements. Test enough to address the actual risk; do not invent a universal coverage percentage or exhaustive combinatorial suite.

## Choose reliable oracles

- Assert observable behavior and durable state, not private method calls, implementation order or a duplicate of the algorithm under test.
- Derive expected values from independently worked examples, approved contracts or properties. Computing the expected result with the production function does not validate that function.
- Test both acceptance and prohibited effects: unauthorized access does not leak data; cancel leaves records unchanged; failed replacement preserves the previous committed dataset.
- Use public boundaries that survive refactoring. Internal structure changes alone should not break a behavior test unless that structure is an explicit contract.
- Include meaningful assertions for error results and side effects; a command exiting successfully or a component rendering is insufficient for a richer requirement.

## Use the right execution level

Pure rule tests are useful for deterministic calculations and transitions. Use actual database integration checks for transactions, constraints, migrations, persistence and concurrency where in-memory substitutes would hide the risk. Contract tests exercise adapters against controlled provider responses; authorized sandbox tests establish real provider behavior separately. UI tests cover visible interaction, focus/keyboard and navigation. Native lifecycle/device behavior requires the native surface; a browser rendering cannot establish it.

Fake only boundaries that make a test uncontrolled or costly, such as clocks, randomness or remote failures. Do not mock every collaborator and then certify real integration. State exactly what the fake proves and what remains unverified. Keep datasets isolated and realistic; never rely on production changes or user secrets to establish red.

## Challenge the check before trusting it

For a behavior-preserving refactor, establish passing checks over the affected outcomes before editing and require the same assertions afterward; do not invent red or require blanket tests for untouched legacy behavior.

For new/changed behavior and bug fixes, observe red for the intended absent/wrong behavior and inspect its message. Missing tools, syntax errors and unrelated failures are not valid red. Where practical, use a safe negative control or targeted mutation in an isolated test copy to check that a green test would detect the defect; do not intentionally damage the live worktree or manufacture historical red evidence. If existing code is already correct, characterization is useful but not retroactive TDD.

Control time, seeds, external responses and ordering. Prefer observable readiness conditions over arbitrary sleeps. Investigate flaky tests with `sdlc-debug`; do not bury them under retries or delete assertions. A corrected test must be justified against the approved outcome, not against the implementation's convenience.

## Visual and generated outputs

Tie visual checks to approved design states, semantic assertions, layout constraints and measured accessibility expectations. A generated concept image is a reference, not a pixel-perfect implementation oracle or measured contrast result. Never autoaccept the new application screenshot as evidence that it matches the old approved intent. Generated code/configuration needs checks on its inputs/contracts and meaningful output behavior, not merely file presence.

Record REQ/AC/test IDs, commands, environment, actual red/green results, relevant regressions and remaining boundaries. Separate test pass, independent QA disposition, SME acceptance and release authorization.
