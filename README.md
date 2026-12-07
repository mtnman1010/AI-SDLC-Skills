# AI-SDLC-Skills

Version 0.5.0 (preview). MIT licensed. Copyright 2026 Jeff Willener.

If you've used an AI coding agent for more than an afternoon, you've probably noticed it will happily make every decision for you. Some of those it should make. Some it shouldn't.

This bundle splits the work. **You're the subject matter expert (SME). You make the product decisions. The AI runs everything else.** You decide what to build, how it looks, where it's hosted, what it can cost and which risks you're OK with. The AI handles the project management, design work, development, security review, code review and QA, and it tells you what it decided for you along the way.

It works for:

1. New products
2. Major and minor enhancements
3. Roadmap features
4. Bug fixes

Agile or Waterfall, your pick. A quick note on Agile: here it means building in slices. A slice is a small piece of the product you can actually demo and use. There are no sprints, story points or ceremonies. You build a slice, see it, fix what's wrong, version it, and move on to the next one. You don't need an existing test suite to start.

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

The full list (D1 to D10) is in the [operating contract](skills/sdlc-facilitate/references/operating-contract.md). If you want a say in something on the right side, just say so at the start of the project and it's yours.

## The hats

One AI, several roles. Each role has its skills, and the reviewer roles run as separate agents so the author never grades its own work.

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

Not every request needs the full process. A bug fix doesn't need a market analysis. The facilitator sorts each request and skips what isn't needed, with a one-line note instead of a question.

| Work type | Runs |
| --- | --- |
| New product | Discovery, requirements, economics and growth, design, hosting and architecture, security, plan, build, review, QA, demo |
| Major enhancement or roadmap feature | Delta requirements, design if UI changes, architecture delta, security, plan, build, review, QA, demo; economics and growth only if cost, pricing, audience or onboarding change |
| Minor enhancement | Delta requirements, build, review, QA; design, architecture and economics only if triggered |
| Bug fix | Confirm expected behavior, security quick check, regression-first fix, review, QA |

An API or service with no screens skips the visual design steps. You get an API contract with examples and contract tests instead.

## Install

Claude Code is the primary platform, and the only one I've run a full project on so far. The others have manifests and generated agent files but **have not been run yet**. See [validation status](evaluations/results.md).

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

Ask your agent to use `sdlc-facilitate` and describe your idea or change. For example:

> Use sdlc-facilitate to add appointment reminders to my scheduling app. Agile, and document only this enhancement.

Here's what to expect:

1. **One question at a time.** Each one has an ID and a recommendation. If you skip one, it comes back.
2. **You pick the depth.** Light requirements or deep triage. Quick mockups or a page spec for every screen. You can change your mind each slice.
3. **Documents get announced.** When a phase document is done, you get the name and path, and you can open it or say continue.
4. **After each demo:** first it asks about bugs to fix now. Then it asks if you're ready to finalize and version the slice (it suggests a version number, and yours wins). Then it asks about the next slice from the backlog.

Later, say "resume". The facilitator keeps state in `docs/sdlc/sdlc-state.md`, or wherever you choose.

A short [worked example](examples/worked-example.md) shows what the records look like after one small enhancement.

## Rules that always apply

- Test-first: a failing check before every behavior change and bug fix; passing checks before and after every refactor.
- No invented evidence, prices, approvals or business rules.
- Independent review: the author never approves its own work.
- Nothing leaves your machine (deploy, publish, purchase, message, tracker write) without your explicit authorization.

One thing to be clear on: these are instructions to the AI, not technical enforcement. Platform permissions and your own judgment still matter.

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

Python 3.10+, standard library only. All three need to pass before a commit. See [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md). If you hit a problem or have an idea, open an issue. I'm happy to take a look.

## Related work

Inspired by [Superpowers](https://github.com/obra/superpowers), [Matt Pocock's skills](https://github.com/mattpocock/skills) and [arozumenko/sdlc-skills](https://github.com/arozumenko/sdlc-skills). Written independently. The [design rationale](evaluations/comparison.md) explains where this one differs and why.
