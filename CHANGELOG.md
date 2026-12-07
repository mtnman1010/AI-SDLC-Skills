# Changelog

## 0.5.0 (2026-12-07)

Changes from the first real end-to-end run (a small personal web app on Claude Code).

- One question per turn by default, asked in a listed order with stable IDs restated each time; partial answers are re-asked, never dropped; options must differ.
- New intake guide: a one-line opening, five ordered questions, no tech-stack question, clearer execution modes (planning only, implementation, dry run as a rehearsal).
- Finished phase documents are announced with their path and a pause; no "ready to proceed?" prompts otherwise.
- Design opens with 4 to 6 verified inspiration links (or search links) and invites screenshots before any style choice; directions are shown as mockups; design review runs before approval.
- Depth is the SME's choice per slice: light or deep requirements triage, quick mockups or page-by-page specs. New page-spec template.
- No-UI products (APIs, services) are detected at intake; design becomes API design with a new API-spec template and contract tests.
- New slice loop after each demo: bugs first, finalize with a suggested version (SME's version wins), then the next slice from a single tagged backlog. New change-request template.
- Versioning: `git init` in the setup task, a commit per task when allowed, a tag, changelog entry and release note per accepted slice.
- Secrets are never repeated back; demos use throwaway accounts; QA checks contrast before demos; security controls must actually stop the threat; Agile plans recommend small demoable slices, not sprints.
- Sustain adds a handoff when work stops.

## 0.4.0 (2026-12-05)

- Added an explicit SME decision list (D1 to D10), including the hosting platform, and a delegated-by-default list for technical choices.
- Added a hosting decision guide with a comparison template for the SME.
- Added the `sdlc-security` skill (security advisor hat): standard pass, quick check and escalation triggers.
- Added a role roster mapping each hat to its skills and agents.
- Added work-type routing: economics and growth run only when triggered; bug fixes skip them without SME sign-off.
- Resolved contradictions in reviewer budget, phase order and question limits.
- Split the operating contract into a short core plus `approvals-and-reviews.md`.
- Rewrote all skills as steps plus red flags, with "Use when" descriptions.
- Rewrote the 8 agents in platform-neutral language and generated Codex, Gemini CLI and Copilot versions.
- Added record templates and a worked example.
- Added Codex, Cursor, Gemini CLI and Copilot manifests, a Claude Code marketplace file, AGENTS.md, CLAUDE.md, CONTRIBUTING.md and a CI workflow.
- Removed private dry-run material from the public files.

## 0.3.0

- Added independent QA, structured debugging, test-design guidance and an optional local tracker workflow.
- Added project-constraint packets for every agent, pre/post checks for refactors, and whole-change review.

## 0.1.0

- First preview: 12 skills and 7 agents for Claude Code.
