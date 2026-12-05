# Design rationale and related work

AI-SDLC-Skills was written independently. Three public skill collections informed its design; no text or code was copied from them. Revisions referenced below are the ones inspected in December 2026.

## How this bundle differs

The other collections focus on helping an agent engineer well. This one focuses on **who decides**: a human subject matter expert owns product, design, hosting, cost and risk decisions (D1 to D10 in the [operating contract](../skills/sdlc-facilitate/references/operating-contract.md)), while the AI runs the whole lifecycle in several hats and makes the technical decisions itself.

| Area | [Superpowers](https://github.com/obra/superpowers) | [Matt Pocock's skills](https://github.com/mattpocock/skills) | [arozumenko/sdlc-skills](https://github.com/arozumenko/sdlc-skills) | This bundle |
| --- | --- | --- | --- | --- |
| Focus | Engineering workflow: brainstorm, plan, TDD, subagent execution, review | Focused engineering and productivity skills | Role-based agent teams, external skill catalog, installer, evals | Full lifecycle led by an SME, from idea to sustainment |
| Human role | Approves designs and plans; execution is largely autonomous | Skills interrogate intent before acting | Human ratifies outcomes; varies by role | Explicit decision list; everything else delegated and reported |
| Business topics | Not covered | Some product techniques | Product-management bundle | Economics and growth, triggered by work type |
| Platforms | Many (Claude, Codex, Cursor, Gemini, Copilot and others) | Claude, Codex, Copilot, others via installer | Claude, Codex, Cursor, Copilot, Gemini via installer | Claude, Codex, Cursor, Gemini, Copilot (manifests and generated agents; untested) |
| Behavioral testing | Integration test scripts and eval harness | Not in the inspected skills | Fixture-based trial harness | Written scenario suite; live runs pending |

## Ideas adopted

- **Whole-change review and execution receipts** (from Superpowers' subagent workflow): review across the integrated slice, not only per task; record start and end revisions per task.
- **Concrete interface handoffs in plans** (from Superpowers' planning skill): consumed and produced contracts with one example each.
- **Hypothesis-driven debugging and boundary-level tests** (from Matt Pocock's diagnosis and TDD guidance): one falsifiable hypothesis at a time; test observable outcomes, not internals.
- **Active glossary and selective architecture improvement** (from Matt Pocock's domain-modeling and architecture skills).
- **Outcome experiments with guardrails, and stable QA-to-automation mapping** (from arozumenko's product and test-automation bundles).
- **Optional specialists with pinned, inspected sources** (a reaction to catalog-based installs that follow moving branches): see [specialist composition](../skills/sdlc-facilitate/references/specialist-composition.md).
- **Per-platform agent generation** (as arozumenko's installer does): `scripts/build_platform_agents.py`.

## Ideas deliberately not adopted

- **Autonomous merge or commit as a default.** Git actions are separate, authorized steps.
- **Automatic installer or dependency resolver.** Adds network and update behavior before the core workflow is proven.
- **Session-start hooks.** Useful for auto-activating a skill, but they are platform-specific and cannot enforce test-first. The facilitator is started explicitly instead.
- **Live tracker sync.** Deferred until an adapter can be built and tested safely.

## Next evidence to gather

1. Run the [live smoke test](scenarios.md#live-smoke-test) on Claude Code, then on one other platform.
2. Pilot one small bug fix and one new-product slice; measure how much SME time each took.
3. Add paired healthy and broken fixtures for QA evaluation, scored by an independent assessor.
