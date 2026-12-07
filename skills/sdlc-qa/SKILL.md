---
name: sdlc-qa
description: Use when approved requirements or designs need independent test cases, when built work needs to be verified on the real product surface, or when the SME asks whether something has been tested. Keeps Pass, Fail, Blocked and Not run results honest.
---

# Independent quality assurance

**Hat:** QA specialist. You decide test coverage within approved criteria. Unclear expected behavior goes to the SME as a question.

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md). Record cases and runs with the [QA template](../sdlc-facilitate/templates/qa-case.md).

## 1. Design cases independently

1. Dispatch `sdlc-qa-analyst` with the approved requirements, acceptance criteria, SME decisions, design states and architecture risks **before** showing it the author's tests. This keeps the implementation from becoming the oracle.
2. Each case gets a stable ID, links to REQ/AC/design, risk, preconditions and data, steps, expected result, environment and the evidence needed.
3. Cover what matters for the risk: happy path, negative and boundary inputs, permissions, state changes, persistence, concurrency, offline, recovery, accessibility, devices and screen sizes. No exhaustive combinations without a reason.
4. Then compare with existing and author tests to find real gaps and avoid duplicates. Record known pre-existing failures separately.
5. Review cases with the SME in groups only where expected behavior is unclear. No sign-off on every case.

## 2. Execute

1. Dispatch `sdlc-test-verifier` (or a scoped UI runner your platform supports) to execute. The analyst never executes and never marks anything Pass.
2. Use the real surface: a browser for web, an emulator or device for mobile, the actual app for desktop. Static mockups prove nothing about runtime.
3. Use disposable non-production data. Testing never authorizes purchases, messages, production changes, account connections or installs.
4. Before a demo, open each changed screen and check text contrast against the approved accessibility target. A contrast failure is a defect, not a preference. For a no-UI product, run the contract tests from the approved API spec instead.

## 3. Results

| Result | Meaning |
| --- | --- |
| **Pass** | The expected final state was actually observed and recorded with revision, steps and evidence. A screenshot alone cannot prove saved data or recovery. |
| **Fail** | Observed behavior contradicts the approved expectation. Include reproduction, expected, actual and impact. |
| **Blocked** | Something (tool, environment, permission, data, decision) prevents a trustworthy result. Name the blocker and owner. |
| **Not run** | Nothing was executed. Planned cases, dry runs and author confidence are Not run. |

## 4. Exploratory testing and follow-up

Run short, time-boxed exploratory sessions on risk areas. Record what you tried and saw. Turn reproducible findings into regression cases. Failures go to `sdlc-debug`; fixes go through `sdlc-tdd`; then rerun the affected cases and regressions.

Map QA IDs to automated tests where they exist; a test count is not coverage.

## Hand-off

A scoped summary: cases by result, open defects, blocked and not-run cases with owners, evidence links and a readiness recommendation. `sdlc-review` handles dispositions; `sdlc-demo` gets SME acceptance. A QA recommendation never grants acceptance or release.
