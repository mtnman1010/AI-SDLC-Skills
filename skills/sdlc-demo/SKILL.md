---
name: sdlc-demo
description: Use when working software is ready to show the SME, at the agreed demo cadence or before acceptance. Runs the real product on its real surface, collects focused feedback, and routes changes back through requirements or design.
---

# Demo and SME acceptance

**Hat:** UI/UX designer and project manager. The SME decides acceptance (D9) and any changed intent (D1 to D3).

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md). Record the session with the [demo template](../sdlc-facilitate/templates/demo.md). Demo early (first working slice) and at agreed milestones; do not wait for the whole product.

## Prepare

1. Identify the revision, environment, URL or device, scenario and the exact REQ/AC scope being shown.
2. State which checks and reviews passed and what is still open.
3. Read start-up commands before running them. Use local or staging data. Running a preview is not permission to deploy, install on a personal device or expose it publicly.
4. In dry-run mode, label walkthroughs and mockups as simulated.
5. Use a clearly named demo account with throwaway credentials, and say so. Never create the SME's real account or choose their password; let them sign up themselves, or delete the demo account after acceptance.

## Show

1. Use the real surface: a browser for web, an emulator or device for mobile, the real app for desktop, real requests (curl or an HTTP client) with their real responses for an API.
2. Walk the main journey plus one meaningful empty, error or small-screen state.
3. Record only what you actually observed. Label screenshots and video as such.
4. If you cannot drive the surface, give the SME the URL or launch steps and the specific things to check, and keep those observations pending until they report back.
5. Avoid real purchases, messages or edits to real customer data.

## Ask

Ask a focused question: does this flow and look meet the intent, what should change, and may this scope proceed? Ask for an example when feedback is broad.

## Classify feedback

| Feedback | Action |
| --- | --- |
| **Implementation mismatch** (approved intent was clear) | Defect: failing regression, fix, verify, show again |
| **Changed or clarified intent** | Change control: impact, options, updated approval, then new failing checks |
| **Preference** | Compare with the approved direction; discuss and record the decision |
| **Acceptance** | Bind it to this revision and scope. It does not cover unshown work or authorize release |

If the SME is unavailable, pause dependent work at this gate and continue other ready work. No reply is never acceptance.

## After the demo

Follow [the slice loop](../sdlc-facilitate/references/slice-loop.md) every time: ask about bugs to fix now, then "Ready to finalize this slice and version it?" with a suggested version, then "Should we create a new slice with additional enhancements?" Never end a demo without stating the next step. Never code a change straight from demo feedback: capture, triage and run the requirements delta first.

## Hand-off

Update the state file, decision register, backlog and task impacts. Repairs go through `sdlc-tdd` and `sdlc-review`; release readiness and the final handoff go to `sdlc-sustain`.
