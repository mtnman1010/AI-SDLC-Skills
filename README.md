# AI-SDLC-Skills

Version 0.4.0 (preview). MIT licensed. Copyright 2026 Jeff Willener.

A software lifecycle where **you, the subject matter expert (SME), make the product decisions and the AI runs everything else**. You decide what to build, how it looks, where it is hosted, what it may cost and which risks are acceptable. The AI does the project management, design work, development, security review, code review and QA, and tells you what it decided on your behalf.

It works for new products, major and minor enhancements, roadmap features and bug fixes, with Agile or Waterfall. No existing test suite is required.

## What you decide, what the AI decides

| You decide | The AI decides and reports |
| --- | --- |
| Product intent, users, scope and priorities | Languages, frameworks and libraries that fit your hosting choice |
| Business rules and acceptance criteria | Code structure, data models and refactoring |
| Visual and UX direction | Test strategy, test tools and harness |
| **Hosting platform** (the AI prepares a comparison and recommends) | Task order, agent roles and review cycles |
| New recurring costs and budgets | CI and build configuration |
| Pricing and public claims (when relevant) | Anything else that does not change one of your decisions |
| Accepting risk, data handling, acceptance and release | |

The full list (D1 to D10) is in the [operating contract](skills/sdlc-facilitate/references/operating-contract.md). You can take back any delegated area at the start of a project.

## The hats

| Hat | Skills | Agents |
| --- | --- | --- |
| Project manager | `sdlc-facilitate`, `sdlc-plan`, `sdlc-tracker` | (main session) |
| Business analyst | `sdlc-discover`, `sdlc-requirements`, `sdlc-economics`, `sdlc-growth` | `sdlc-artifact-author`, `sdlc-context-reviewer` |
| UI/UX designer | `sdlc-design`, `sdlc-demo` | `sdlc-artifact-author`, `sdlc-design-reviewer` |
| Developer | `sdlc-architecture`, `sdlc-tdd`, `sdlc-debug` | `sdlc-implementer` |
| Security advisor | `sdlc-security` | `sdlc-security-reviewer` |
| Senior code reviewer | `sdlc-review` | `sdlc-code-reviewer` |
| QA specialist | `sdlc-qa` | `sdlc-qa-analyst`, `sdlc-test-verifier` |
| Release and operations | `sdlc-sustain` | (main session) |

## Which phases run

The facilitator classifies each request and skips what is not needed, with a one-line note instead of asking you.

| Work type | Runs |
| --- | --- |
| New product | Discovery, requirements, economics and growth, design, hosting and architecture, security, plan, build, review, QA, demo |
| Major enhancement or roadmap feature | Delta requirements, design if UI changes, architecture delta, security, plan, build, review, QA, demo; economics and growth only if cost, pricing, audience or onboarding change |
| Minor enhancement | Delta requirements, build, review, QA; design, architecture and economics only if triggered |
| Bug fix | Confirm expected behavior, security quick check, regression-first fix, review, QA |

## Install

Claude Code is the primary platform. The other platforms have manifests and generated agent files but **have not been run yet**; see [validation status](evaluations/results.md).

### Claude Code

```text
/plugin marketplace add mtnman1010/AI-SDLC-Skills
/plugin install ai-sdlc-skills@ai-sdlc-skills
```

Then run `/ai-sdlc-skills:sdlc-facilitate`. For local testing, `claude --plugin-dir /path/to/AI-SDLC-Skills` loads it without installing.

Manual alternative: copy `skills/*` into `.claude/skills/` and `agents/*.md` into `.claude/agents/` (project) or the same folders under `~/.claude/` (personal). Use one route only, or you get every skill twice.

### Codex

Copy `skills/*` into `.agents/skills/` (project) or `~/.agents/skills/` (personal), and `platforms/codex/agents/*.toml` into `.codex/agents/`. A Codex plugin manifest is in `.codex-plugin/plugin.json` for marketplace installs.

### Cursor

Install from the repository as a plugin (manifest in `.cursor-plugin/plugin.json`), or copy `skills/*` into your project's skills folder.

### Gemini CLI

```text
gemini extensions install https://github.com/mtnman1010/AI-SDLC-Skills
```

Copy `platforms/gemini/agents/*.md` into `.gemini/agents/` to use the reviewer agents.

### GitHub Copilot CLI

```text
copilot plugin install mtnman1010/AI-SDLC-Skills
```

The root `plugin.json` points Copilot to `skills/` and to `platforms/copilot/agents/`. Manual alternative: copy those into `.github/skills/` and `.github/agents/`.

### Platforms without subagents

The skills still work. Independent reviews run in a fresh session with only the review packet, or are recorded as pending. Self-review is never relabeled as independent.

## Start

Ask your agent to use `sdlc-facilitate` and describe your idea or change, for example:

> Use sdlc-facilitate to add appointment reminders to my scheduling app. Agile, and document only this enhancement.

Later, say "resume". The facilitator keeps state in `docs/sdlc/sdlc-state.md` (or wherever you choose).

A short [worked example](examples/worked-example.md) shows what the records look like after one small enhancement.

## Rules that always apply

- Test-first: a failing check before every behavior change and bug fix; passing checks before and after every refactor.
- No invented evidence, prices, approvals or business rules.
- Independent review: the author never approves its own work.
- Nothing leaves your machine (deploy, publish, purchase, message, tracker write) without your explicit authorization.

These are instructions to the AI, not technical enforcement. Platform permissions and your own judgment still matter.

## Repository layout

| Path | Contents |
| --- | --- |
| `skills/` | 16 skills; shared contract, references and templates under `skills/sdlc-facilitate/` |
| `agents/` | 8 agents in Claude Code format (the source of truth) |
| `platforms/` | Generated Codex, Gemini and Copilot agent files |
| `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `gemini-extension.json`, `plugin.json` | Platform manifests |
| `examples/` | Worked example |
| `evaluations/` | Scenario suite, validation status, design rationale |
| `scripts/`, `tests/` | Validator, agent generator, release packager and their tests |

## Develop

```text
python -B scripts/build_platform_agents.py    # after editing agents/
python -B scripts/validate_bundle.py
python -B -m unittest discover -s tests -v
```

Python 3.10+, standard library only. See [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md).

## Related work

Inspired by [Superpowers](https://github.com/obra/superpowers), [Matt Pocock's skills](https://github.com/mattpocock/skills) and [arozumenko/sdlc-skills](https://github.com/arozumenko/sdlc-skills). Written independently; see the [design rationale](evaluations/comparison.md).
