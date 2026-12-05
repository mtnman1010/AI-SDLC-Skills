# AGENTS.md

Guidance for any AI agent (or person) editing this repository. This repo **is** the skill bundle; it is not a project that uses the skills.

## Layout

- `skills/<name>/SKILL.md`: one skill per folder. Folder name equals the `name` field.
- `skills/sdlc-facilitate/references/`: the shared operating contract and references every skill links to.
- `skills/sdlc-facilitate/templates/`: record templates.
- `agents/*.md`: agent definitions in Claude Code format. **Source of truth** for all platforms.
- `platforms/{codex,gemini,copilot}/agents/`: generated. Never edit by hand.
- `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `gemini-extension.json`, `plugin.json`: platform manifests. Keep `name` and `version` identical in all of them.

## Commands

```text
python -B scripts/build_platform_agents.py         # regenerate platform agents after editing agents/
python -B scripts/validate_bundle.py               # structure, metadata, links, manifests
python -B -m unittest discover -s tests -v         # regression tests
```

All three must pass before a commit. Python 3.10+, standard library only.

## Writing rules for skills and agents

- Frontmatter `description` starts with "Use when" (skills) and names concrete triggers.
- Open each skill with its hat and the decisions the SME owns. Then numbered steps, then a red-flags table, then the hand-off.
- Prefer "do X" over chains of "do not Y". Replace judgment words ("meaningful", "appropriate") with a list, a threshold or an example.
- Link to the operating contract instead of restating it. Keep each `SKILL.md` under about 6 KB; move detail into `references/`.
- Never name a specific platform's tools in a skill body unless you give the equivalent for the others.
- The SME decision list (D1 to D10) lives only in the operating contract. Change it there, then update README.

## Do not commit

- Anything from the parent folder outside this repository (private examples, reference documents, dry-run projects).
- Real project names, customer data, secrets or local settings (`.env`, `.claude/settings.local.json`).

## Releases

Bump the version in every manifest and `CHANGELOG.md` together. Record any real platform run in `evaluations/results.md`.
