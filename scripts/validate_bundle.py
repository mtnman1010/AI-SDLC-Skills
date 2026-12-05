"""Validate this package's structure without third-party dependencies.

This checks the intentionally simple frontmatter used in this bundle, not all YAML
syntax or behavioral quality. Run from any working directory with Python 3.10+.
"""

from pathlib import Path
import importlib.util
import json
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_SKILLS = {
    "sdlc-facilitate", "sdlc-discover", "sdlc-requirements", "sdlc-economics",
    "sdlc-growth", "sdlc-design", "sdlc-architecture", "sdlc-plan",
    "sdlc-tdd", "sdlc-review", "sdlc-demo", "sdlc-sustain",
    "sdlc-qa", "sdlc-debug", "sdlc-tracker", "sdlc-security",
}
EXPECTED_AGENTS = {
    "sdlc-artifact-author", "sdlc-context-reviewer", "sdlc-design-reviewer",
    "sdlc-implementer", "sdlc-code-reviewer", "sdlc-test-verifier",
    "sdlc-security-reviewer",
    "sdlc-qa-analyst",
}
MANIFESTS = (
    ".claude-plugin/plugin.json", ".codex-plugin/plugin.json", ".cursor-plugin/plugin.json",
    "gemini-extension.json", "plugin.json",
)
REQUIRED_RESOURCES = (
    "README.md", "LICENSE", "AGENTS.md", "CLAUDE.md", "GEMINI.md", "CHANGELOG.md",
    ".claude-plugin/marketplace.json",
    "skills/sdlc-facilitate/references/operating-contract.md",
    "skills/sdlc-facilitate/references/approvals-and-reviews.md",
    "skills/sdlc-facilitate/references/artifacts.md",
    "skills/sdlc-facilitate/references/specialist-composition.md",
    "skills/sdlc-facilitate/templates/sdlc-state.md",
    "skills/sdlc-facilitate/templates/decision-register.md",
    "skills/sdlc-architecture/references/hosting-decision.md",
    "skills/sdlc-tdd/references/test-design.md",
    "evaluations/scenarios.md",
)
READ_ONLY_AGENTS = {
    "sdlc-context-reviewer", "sdlc-design-reviewer", "sdlc-code-reviewer",
    "sdlc-security-reviewer", "sdlc-qa-analyst",
}


def validate(root: Path) -> list[str]:
    errors = []
    versions = {}
    for relative in MANIFESTS:
        manifest_path = root / relative
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"Plugin manifest {relative} is missing or invalid: {exc}")
            continue
        if not isinstance(manifest, dict):
            errors.append(f"Plugin manifest {relative} must be a JSON object")
            continue
        if manifest.get("name") != "ai-sdlc-skills":
            errors.append(f"Plugin manifest {relative} has an unexpected package name")
        if not re.fullmatch(r"\d+\.\d+\.\d+", str(manifest.get("version", ""))):
            errors.append(f"Plugin manifest {relative} needs a semantic version")
        if not isinstance(manifest.get("description"), str) or not manifest["description"].strip():
            errors.append(f"Plugin manifest {relative} needs a description")
        versions[relative] = manifest.get("version")
    if len(set(versions.values())) > 1:
        errors.append(f"Plugin manifest versions differ: {versions}")
    skill_paths = sorted((root / "skills").glob("*/SKILL.md"))
    agent_paths = sorted((root / "agents").glob("*.md"))
    actual_skills = {path.parent.name for path in skill_paths}
    actual_agents = {path.stem for path in agent_paths}
    for kind, expected, actual in (
        ("skills", EXPECTED_SKILLS, actual_skills),
        ("agents", EXPECTED_AGENTS, actual_agents),
    ):
        if expected != actual:
            errors.append(f"{kind}: missing={sorted(expected - actual)}, unexpected={sorted(actual - expected)}")

    for path in skill_paths + agent_paths:
        text = path.read_text(encoding="utf-8-sig")
        relative = path.relative_to(root)
        match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
        if not match:
            errors.append(f"{relative}: missing frontmatter")
            continue
        header = match.group(1)
        fields = dict(re.findall(r"^([a-z-]+):[ \t]*(.*)$", header, re.M))
        expected_name = path.parent.name if path.name == "SKILL.md" else path.stem
        if fields.get("name") != expected_name or not re.fullmatch(r"[a-z0-9-]{1,63}", fields.get("name", "")):
            errors.append(f"{relative}: invalid or mismatched name")
        description = fields.get("description", "").strip()
        if not description:
            errors.append(f"{relative}: empty description")
        elif len(description) > 1024:
            errors.append(f"{relative}: description longer than 1024 characters")
        elif ": " in description and not description.startswith('"'):
            errors.append(f"{relative}: unquoted ': ' in description is invalid YAML")
        if path.name == "SKILL.md" and not description.startswith("Use when"):
            errors.append(f"{relative}: skill description must start with 'Use when'")
        if path in agent_paths:
            tools = {tool.strip() for tool in fields.get("tools", "").split(",")}
            if not fields.get("tools"):
                errors.append(f"{relative}: agent needs an explicit tool boundary")
            if path.stem in READ_ONLY_AGENTS and tools - {"Read", "Glob", "Grep"}:
                errors.append(f"{relative}: reviewer has write/execution capabilities")
            for preload in re.findall(r"^  - ([a-z0-9-]+)$", header, re.M):
                if preload not in actual_skills:
                    errors.append(f"{relative}: unresolved preloaded skill {preload}")

    for path in root.rglob("*.md"):
        text = path.read_text(encoding="utf-8-sig")
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                continue
            target = target.split("#", 1)[0]
            resolved = (path.parent / target).resolve()
            if not resolved.is_relative_to(root.resolve()):
                errors.append(f"{path.relative_to(root)}: local link escapes bundle: {target}")
            elif not resolved.exists():
                errors.append(f"{path.relative_to(root)}: broken local link: {target}")

    for required in REQUIRED_RESOURCES:
        if not (root / required).is_file():
            errors.append(f"Missing required package resource: {required}")

    generator = root / "scripts/build_platform_agents.py"
    if generator.is_file():
        spec = importlib.util.spec_from_file_location("build_platform_agents_check", generator)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        try:
            errors.extend(f"platform agents: {problem}" for problem in module.stale_outputs(root))
        except (OSError, ValueError, KeyError) as exc:
            errors.append(f"platform agents: {exc}")
    else:
        errors.append("Missing required package resource: scripts/build_platform_agents.py")
    return errors


if __name__ == "__main__":
    problems = validate(ROOT)
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    print(f"PASS: {len(MANIFESTS)} platform manifests, {len(EXPECTED_SKILLS)} skills, {len(EXPECTED_AGENTS)} agents, generated platform agents, role boundaries and local links.")
    print("Behavior on real platforms requires separate evaluation (see evaluations/results.md).")
