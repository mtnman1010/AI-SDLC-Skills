# Contributing

Thanks for helping improve AI-SDLC-Skills.

1. Open an issue describing the real problem you hit: the platform, the step, what the agent did and what you expected.
2. Keep changes small and focused. Follow the writing rules in [AGENTS.md](AGENTS.md).
3. If you edit `agents/`, run `python -B scripts/build_platform_agents.py` and commit the regenerated files.
4. Run the validator and tests (see AGENTS.md). CI runs them on every push and pull request.
5. If you changed behavior-shaping text, add or update a scenario in [evaluations/scenarios.md](evaluations/scenarios.md) and describe how you checked it.
6. If your pull request was written with an AI agent, say which agent and model.

By contributing you agree your work is licensed under the MIT license in [LICENSE](LICENSE).
