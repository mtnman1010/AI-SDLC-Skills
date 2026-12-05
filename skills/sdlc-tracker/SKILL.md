---
name: sdlc-tracker
description: Use when the SME wants work items kept as local records outside the spec, or wants a proposed mapping to Jira, GitHub Issues or another tracker. Prepares local records and previewable change sets only; performs no remote synchronization.
---

# Optional tracker workflow

**Hat:** project manager. This skill is optional. The workflow runs fine with tasks kept in the plan or spec.

Read [the operating contract](../sdlc-facilitate/references/operating-contract.md). This release has **no live tracker integration**. Never request credentials, call issue APIs, create tickets or claim to have synced.

## Choose a mode (once, at intake)

| Mode | Use when |
| --- | --- |
| None | Small change; tasks live in the plan or spec |
| Local records | The SME wants a separate list of tasks and defects in the repository |
| Provider mapping | The SME plans to use Jira, GitHub Issues or another tracker later |

## Local records

Keep each item with: stable local ID, title, type, outcome, linked REQ/AC/design IDs and baseline, dependencies, owner, status, priority, verification evidence, SME acceptance (separate field), open decisions and history. Link to controlling requirements instead of copying them.

Status "Done" is never SME acceptance, QA evidence or release permission.

## Provider mapping

1. Draft a mapping for the named provider: project, issue types, allowed status transitions, required and custom fields, link types, owner rules, and which side owns each field.
2. Mark every mapping `unverified` until a real adapter can read the provider's configuration. Do not assume Epic/Story/Task.
3. Prepare a change set preview: local ID, proposed action, target, changed fields, source baseline, links, reason and expected prior state. Mark it `Not executed`.
4. Keep personal data to a minimum; never put secrets in records.

## Before any future live adapter

A live adapter needs, at minimum: verified provider capabilities, least-privilege credentials stored outside the repository, an authorized test project, check-before-create de-duplication, stored external IDs, stale-update rejection, bounded retries, and tests for pagination, rate limits, permissions and partial failures. Until then, exporting a preview authorizes nothing (D9).
