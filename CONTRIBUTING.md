# Contributing

Thanks for stopping by. If you want to help improve AI-SDLC-Skills, here's how it works.

1. **Start with an issue.** Tell me the real problem you hit: the platform, the step, what the agent did and what you expected. A short transcript excerpt helps a lot.
2. **Keep changes small and focused.** Follow the writing rules in [AGENTS.md](AGENTS.md).
3. **If you edit `agents/`**, run `python -B scripts/build_platform_agents.py` and commit the regenerated files. The platform copies are generated, so don't edit them by hand.
4. **Run the validator and tests** (see AGENTS.md). CI runs them on every push and pull request anyway, but it's faster to catch problems locally.
5. **If you changed how the AI behaves**, add or update a scenario in [evaluations/scenarios.md](evaluations/scenarios.md) and say how you checked it.
6. **If an AI agent wrote your pull request**, say which agent and model. No judgment, I just want to know.

By contributing, you agree your work is licensed under the MIT license in [LICENSE](LICENSE).

If you have questions, open an issue. I'm happy to help.
