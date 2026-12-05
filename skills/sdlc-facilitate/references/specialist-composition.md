# Optional specialist composition

Read this when considering supplemental skills or role-specific guidance. The bundle remains self-contained. This document defines a review/recording contract; it is not an executable registry, installer, dependency resolver or permission to fetch upstream code.

## Choose a small useful set

Start from an actual role/capability gap, such as native Android UI, accessibility testing or data migration expertise. Check installed capabilities first. Explain the specialist's purpose, platform fit, extra context/usage and alternatives. Adding a free, license-compatible specialist inside delegated scope is an AI decision; one that adds cost or accounts is an SME D5 decision. Ask once, not for every invocation. Unavailable optional skills do not block core work. Required verification remains pending until a real capability exists.

Record each selected dependency in the project's existing state/configuration:

| Field | Meaning |
| --- | --- |
| Logical identity and role | Unique skill name, owner/source and the specific capability it supplies |
| Source and immutable revision | Repository, subdirectory and verified commit; a release tag may be recorded alongside it, while a moving main/latest reference alone is not a reproducible pin |
| License and provenance | License at that revision, attribution obligations, inspected source and any retained notices |
| Availability and mode | Installed and inspected, proposed/unavailable, or disabled; never claim installation from a catalog entry |
| Capabilities and side effects | Tools/platform prerequisites, code/commands/hooks or external-service behavior, allowed paths and authorization bounds |
| Contract compatibility | Which project requirements, TDD/review rules and SME decisions apply; unresolved conflicts and their disposition |
| Context and composition | Resolved entrypoint/references, relevant role overlay, expected deliverable and independent reviewer |
| Evaluation and update evidence | Host/version tested, scenarios/results, selected version, update diff, rollback copy and next review owner |

A curated catalog lists candidates; a project selection records what was actually enabled. Avoid loading every specialist into every task. Pass a bounded brief with relevant context, approved constraints and resolved paths. Avoid installing both a bundled and external copy of the same capability under confusing duplicate names.

## Preserve instructions and intent

Inspect the actual instructions/resources, license and install behavior before adoption. A skill description or star count does not establish compatibility. Follow the host's instruction hierarchy and the SME's authorized scope. A specialist's autonomous commit/merge, per-assertion approval, optional-test or aesthetic preferences cannot silently replace the project's agreed rules. Surface a material conflict and use a compatible specialist or a separate role brief; never pretend conflicting instructions were satisfied.

Keep upstream content unchanged when practical and put project-specific constraints in a separately identified role brief. If adapting upstream text, retain applicable notices and record the origin/revision and changes. Do not redistribute a dependency as original work or assume the bundle's MIT license overrides its license. This package was independently authored; selected external examples are references, not automatically bundled dependencies.

## Update deliberately

Propose a version change with a source diff and reason. Recheck instructions, dependencies, licenses and side effects; run affected behavioral/host smoke checks before updating the project selection. Preserve the last known-good version and identify rollback. Do not follow a moving branch silently, rewrite an approved project baseline to match upstream, or install extra hooks/tools without authorization.

A future resolver must additionally verify source identity and integrity, safely contain extraction/paths, preview writes and collisions, preserve user customizations, support interrupted-install recovery and separate downloading from executing/installing. Until implemented and tested, use an explicitly reviewed host/manual installation route. Live Jira remains deferred independently of specialist composition.
