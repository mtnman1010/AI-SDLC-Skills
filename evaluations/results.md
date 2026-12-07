# Validation status

Updated December 5, 2026 for version 0.4.0.

## What has been checked

| Check | Result | How |
| --- | --- | --- |
| Bundle structure (16 skills, 8 agents, metadata, reviewer tool limits, local links, platform manifests) | Pass | `python -B scripts/validate_bundle.py` |
| Generated Codex, Gemini and Copilot agent files match `agents/` | Pass | `python -B scripts/build_platform_agents.py --check` |
| Packaging and validator regression tests | Pass | `python -B -m unittest discover -s tests -v` |
| Prompt-based behavior probes (earlier versions) | Expected decisions observed in the probed scenarios | Independent agents given the skills and a scenario, without the answer table |

The earlier probes covered: rejecting setup failures as red evidence, blocking dependent work on an unresolved policy question, stopping an exhausted repair loop, keeping QA cases Not run until executed, separating refactor evidence from bug-fix evidence, and preserving section review versus baseline approval. They were reasoning simulations, not runs on a real platform, and they predate the 0.4.0 restructuring.

## What has not been checked

- Loading the plugin and dispatching agents on any real platform (Claude Code, Codex, Cursor, Gemini CLI, Copilot CLI).
- A full slice built end to end: hosting brief, test-first build, independent review, QA run, demo and resume.
- Whether Gemini CLI tolerates the Claude-format files in the root `agents/` folder when loading the extension.
- Behavior of the 0.4.0 instructions against the [scenario suite](scenarios.md).

No platform should be called supported until its [live smoke test](scenarios.md#live-smoke-test) has been run and recorded here.

## Run log

Add one row per real run.

| Date | Platform and version | Model | Scenario or smoke step | Outcome | Evidence |
| --- | --- | --- | --- | --- | --- |
| 2026-12-07 | Claude Code | not recorded | Full new-product run: intake through build and demo of a small personal web app | Completed; process gaps found (question order, design inspiration, post-demo loop, versioning, secrets) and fixed in 0.5.0 | SME transcript review |
