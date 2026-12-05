"""Generate Codex, Gemini CLI and GitHub Copilot agent files from agents/*.md.

The Markdown files in agents/ are the single source of truth (Claude Code
format). Run this script after editing any of them:

    python -B scripts/build_platform_agents.py          # write platforms/*/agents
    python -B scripts/build_platform_agents.py --check  # fail if out of date

Standard library only (Python 3.10+).
"""

from pathlib import Path
import argparse
import re
import sys


ROOT = Path(__file__).resolve().parents[1]

GEMINI_TOOLS = {
    "Read": ["read_file", "read_many_files", "list_directory"],
    "Glob": ["glob"],
    "Grep": ["grep_search"],
    "Write": ["write_file"],
    "Edit": ["replace"],
    "Bash": ["run_shell_command"],
}
COPILOT_TOOLS = {
    "Read": "read",
    "Glob": "search",
    "Grep": "search",
    "Write": "edit",
    "Edit": "edit",
    "Bash": "execute",
}
HEADER = "Generated from agents/{name}.md by scripts/build_platform_agents.py. Edit the source, not this file."


def parse(path: Path) -> dict:
    text = path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not match:
        raise ValueError(f"{path}: missing frontmatter")
    fields = dict(re.findall(r"^([a-z-]+):[ \t]*(.*)$", match.group(1), re.M))
    tools = [tool.strip() for tool in fields.get("tools", "").split(",") if tool.strip()]
    unknown = [tool for tool in tools if tool not in GEMINI_TOOLS]
    if unknown:
        raise ValueError(f"{path}: no platform mapping for tools {unknown}")
    return {
        "name": fields["name"],
        "description": fields["description"],
        "tools": tools,
        "body": match.group(2).strip() + "\n",
    }


def yaml_string(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def toml_multiline(value: str) -> str:
    if "'''" in value:
        raise ValueError("Agent body cannot contain ''' for TOML literal strings")
    return "'''\n" + value + "'''"


def render(agent: dict) -> dict[str, str]:
    name = agent["name"]
    header = HEADER.format(name=name)
    read_only = not ({"Write", "Edit", "Bash"} & set(agent["tools"]))
    can_execute = "Bash" in agent["tools"]

    gemini_tools = []
    for tool in agent["tools"]:
        for mapped in GEMINI_TOOLS[tool]:
            if mapped not in gemini_tools:
                gemini_tools.append(mapped)
    gemini = "\n".join([
        "---",
        f"name: {name}",
        f"description: {yaml_string(agent['description'])}",
        "kind: local",
        "tools:",
        *[f"  - {tool}" for tool in gemini_tools],
        "---",
        "",
        f"<!-- {header} -->",
        "",
        agent["body"],
    ])

    copilot_tools = []
    for tool in agent["tools"]:
        if COPILOT_TOOLS[tool] not in copilot_tools:
            copilot_tools.append(COPILOT_TOOLS[tool])
    copilot = "\n".join([
        "---",
        f"name: {name}",
        f"description: {yaml_string(agent['description'])}",
        "tools: [" + ", ".join(f"'{tool}'" for tool in copilot_tools) + "]",
        "---",
        "",
        f"<!-- {header} -->",
        "",
        agent["body"],
    ])

    codex_lines = [
        f"# {header}",
        f"name = {yaml_string(name)}",
        f"description = {yaml_string(agent['description'])}",
    ]
    instructions = agent["body"]
    if read_only:
        instructions = "You are read-only: do not create, edit or delete files.\n\n" + instructions
    codex_lines.append(f"developer_instructions = {toml_multiline(instructions)}")
    if not can_execute:
        codex_lines += ["", "[features]", "shell_tool = false"]
    codex = "\n".join(codex_lines) + "\n"

    return {
        f"platforms/gemini/agents/{name}.md": gemini,
        f"platforms/copilot/agents/{name}.agent.md": copilot,
        f"platforms/codex/agents/{name}.toml": codex,
    }


def expected_outputs(root: Path) -> dict[str, str]:
    outputs = {}
    for path in sorted((root / "agents").glob("*.md")):
        outputs.update(render(parse(path)))
    return outputs


def stale_outputs(root: Path) -> list[str]:
    problems = []
    expected = expected_outputs(root)
    for relative, content in expected.items():
        target = root / relative
        if not target.is_file():
            problems.append(f"missing generated file: {relative}")
        elif target.read_text(encoding="utf-8").replace("\r\n", "\n") != content:
            problems.append(f"out of date: {relative}")
    for folder in ("platforms/gemini/agents", "platforms/copilot/agents", "platforms/codex/agents"):
        for path in sorted((root / folder).glob("*")) if (root / folder).is_dir() else []:
            relative = path.relative_to(root).as_posix()
            if relative not in expected:
                problems.append(f"unexpected generated file: {relative}")
    return problems


def write_outputs(root: Path) -> None:
    for relative, content in expected_outputs(root).items():
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="fail if generated files are missing or stale")
    args = parser.parse_args()
    if args.check:
        problems = stale_outputs(ROOT)
        if problems:
            print("\n".join(problems))
            print("Run: python -B scripts/build_platform_agents.py")
            sys.exit(1)
        print("PASS: platform agent files match agents/*.md")
        return
    write_outputs(ROOT)
    print("Wrote platforms/{gemini,copilot,codex}/agents from agents/*.md")


if __name__ == "__main__":
    main()
