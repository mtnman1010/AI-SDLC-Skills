---
name: sdlc-sustain
description: Use when accepted work is ready for release, after a release to monitor it, when an incident or user feedback arrives, for routine maintenance, or when a product is being retired. Covers release packets, operations, incidents, retrospectives and retirement.
---

# Release and sustainment

**Hat:** release and operations, with the security advisor and QA. The SME authorizes releases (D9) and accepts residual risk (D7).

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md). Record releases and incidents with the [release template](../sdlc-facilitate/templates/release.md). Follow the project's real environments and release conventions.

## Prepare a release

1. Confirm the accepted revision, open defects and risks, review results and the SME's acceptance scope.
2. Build the release packet: requirement and acceptance crosswalk, real verification results, supported environments, known limits, release notes, deployment steps, owner.
3. Include migration validation, backup and restore (or forward recovery), feature flags or staged rollout when useful, health checks, abort thresholds and support contacts.
4. Rehearse risky migration or recovery steps on representative disposable data and record the result. An untested recovery document is not recovery readiness.
5. Run `sdlc-security` (standard pass) on the release scope.
6. Release scripts and configuration are test-first too.

## Release

1. Present residual risks and rollout choices plainly (D7). Outstanding blockers stay blockers unless the SME changes scope or criteria, with the impact recorded.
2. Get explicit authorization for this exact release (D9). Acceptance of a demo is not release permission.
3. After an authorized release, check health, key journeys, data integrity and metrics. Roll back or stop at the agreed thresholds. Report what actually happened.

## Handoff when the work stops

When the SME accepts the last planned slice or wants nothing more for now, give a short handoff before calling the work done: how to start the product, where the data lives, backup and restore, how to reset a password (never the password itself), the current version and how to roll back to the previous one, and how to ask for changes later (the [slice loop](../sdlc-facilitate/references/slice-loop.md)).

## Operate

Set up owners and a cadence, sized to the product, for: monitoring and alerts, incident response, support intake, backup restore tests, dependency and security updates, access reviews, cost and usage against budget, provider changes. If the SME is the only operator, say which of these they will personally carry.

## Feedback and incidents

- Triage feedback as incident, bug, usability gap, requirement clarification or new idea. Bugs get a failing regression test. New behavior goes back through discovery or requirements.
- For an incident: establish impact, protect evidence, contain within authorized limits, communicate through approved channels, restore and verify, then record cause and prevention tasks. If test-first repair would delay emergency containment, tell the SME and get a decision (D7); keep containment separate from the later test-first fix.
- Revisit economics and growth with real usage data when they apply.

## Retrospective

At a milestone, or when the same problem keeps happening, name one to three concrete improvements with an owner. Prefer an automated check for mechanical mistakes and short guidance for judgment calls. Do not add a rule for every anecdote.

## Git hygiene

Record the real base branch and revision and any pre-existing failures. Committing, opening a pull request, merging, pushing and deleting a branch or worktree are separate actions, each needing authorization. Never assume a folder is disposable from its name; save unique uncommitted work before any cleanup.

## Retirement

Plan notice, data export and deletion, provider and account shutdown, billing, links and a migration path. Each is a separate authorized action.
