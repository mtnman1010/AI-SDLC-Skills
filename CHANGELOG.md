# Changelog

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
