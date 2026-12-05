# AI-SDLC-Skills (Gemini CLI extension context)

This extension provides the AI-SDLC skills in `skills/`. To start or resume a project, use the `sdlc-facilitate` skill; it routes to the other `sdlc-*` skills.

Subagents for Gemini CLI are generated in `platforms/gemini/agents/`. Copy them into your project's `.gemini/agents/` folder to use them. The root `agents/` folder is in Claude Code format.

When a step calls for an independent reviewer and no subagent is available, run the review in a fresh session with only the review packet, or record the review as pending. Never relabel self-review as independent.
