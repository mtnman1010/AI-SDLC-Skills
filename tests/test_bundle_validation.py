"""Exercise distributable-package contracts, including invalid package copies."""

import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_bundle", ROOT / "scripts/validate_bundle.py")
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class BundleContracts(unittest.TestCase):
    def test_qa_analyst_cannot_gain_execution_or_write_tools(self):
        with tempfile.TemporaryDirectory(prefix="sdlc-validation-") as temp:
            copy = Path(temp) / "bundle"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            agent = copy / "agents/sdlc-qa-analyst.md"
            agent.write_text(agent.read_text(encoding="utf-8").replace(
                "tools: Read, Glob, Grep", "tools: Read, Glob, Grep, Write, Bash"
            ), encoding="utf-8")
            errors = VALIDATOR.validate(copy)
            self.assertTrue(any("sdlc-qa-analyst" in error and "capabilities" in error for error in errors))

    def test_expanded_workflow_roles_are_required(self):
        self.assertTrue({"sdlc-qa", "sdlc-debug", "sdlc-tracker"}.issubset(VALIDATOR.EXPECTED_SKILLS))
        self.assertIn("sdlc-qa-analyst", VALIDATOR.EXPECTED_AGENTS)

    def test_test_design_reference_is_required(self):
        with tempfile.TemporaryDirectory(prefix="sdlc-validation-") as temp:
            copy = Path(temp) / "bundle"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            reference = copy / "skills/sdlc-tdd/references/test-design.md"
            if reference.exists():
                reference.unlink()
            self.assertTrue(any("test-design.md" in error for error in VALIDATOR.validate(copy)))

    def test_real_package_is_valid(self):
        self.assertEqual(VALIDATOR.validate(ROOT), [])

    def test_manifest_names_the_distributable(self):
        path = ROOT / ".claude-plugin/plugin.json"
        self.assertTrue(path.is_file(), "Claude plugin manifest is not packaged")
        manifest = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "ai-sdlc-skills")
        self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
        self.assertTrue(manifest.get("description"))
        self.assertTrue((ROOT / "skills/sdlc-facilitate/SKILL.md").is_file())
        self.assertTrue((ROOT / "agents/sdlc-implementer.md").is_file())

    def test_invalid_plugin_metadata_is_rejected(self):
        with tempfile.TemporaryDirectory(prefix="sdlc-validation-") as temp:
            copy = Path(temp) / "bundle"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            manifest = copy / ".claude-plugin/plugin.json"
            manifest.parent.mkdir(exist_ok=True)
            manifest.write_text(json.dumps({"name": "wrong-name", "version": "not-a-version"}), encoding="utf-8")
            self.assertTrue(any("manifest" in error.lower() for error in VALIDATOR.validate(copy)))

    def test_invalid_json_is_reported_without_crashing(self):
        with tempfile.TemporaryDirectory(prefix="sdlc-validation-") as temp:
            copy = Path(temp) / "bundle"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            manifest = copy / ".claude-plugin/plugin.json"
            manifest.parent.mkdir(exist_ok=True)
            manifest.write_text("{broken", encoding="utf-8")
            self.assertTrue(any("manifest" in error.lower() for error in VALIDATOR.validate(copy)))

    def test_missing_shared_contract_is_rejected(self):
        with tempfile.TemporaryDirectory(prefix="sdlc-validation-") as temp:
            copy = Path(temp) / "bundle"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            (copy / "skills/sdlc-facilitate/references/operating-contract.md").unlink()
            self.assertTrue(any("operating-contract.md" in error for error in VALIDATOR.validate(copy)))

    def _copy(self, temp):
        copy = Path(temp) / "bundle"
        shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        return copy

    def test_security_skill_is_required(self):
        self.assertIn("sdlc-security", VALIDATOR.EXPECTED_SKILLS)
        with tempfile.TemporaryDirectory(prefix="sdlc-validation-") as temp:
            copy = self._copy(temp)
            shutil.rmtree(copy / "skills/sdlc-security")
            self.assertTrue(any("sdlc-security" in error for error in VALIDATOR.validate(copy)))

    def test_manifest_versions_must_match(self):
        with tempfile.TemporaryDirectory(prefix="sdlc-validation-") as temp:
            copy = self._copy(temp)
            path = copy / ".codex-plugin/plugin.json"
            manifest = json.loads(path.read_text(encoding="utf-8"))
            manifest["version"] = "9.9.9"
            path.write_text(json.dumps(manifest), encoding="utf-8")
            self.assertTrue(any("versions differ" in error for error in VALIDATOR.validate(copy)))

    def test_skill_description_needs_trigger(self):
        with tempfile.TemporaryDirectory(prefix="sdlc-validation-") as temp:
            copy = self._copy(temp)
            skill = copy / "skills/sdlc-debug/SKILL.md"
            skill.write_text(skill.read_text(encoding="utf-8").replace(
                "description: Use when", "description: Helps when", 1), encoding="utf-8")
            self.assertTrue(any("sdlc-debug" in error and "Use when" in error for error in VALIDATOR.validate(copy)))

    def test_stale_platform_agents_are_rejected(self):
        with tempfile.TemporaryDirectory(prefix="sdlc-validation-") as temp:
            copy = self._copy(temp)
            agent = copy / "agents/sdlc-code-reviewer.md"
            agent.write_text(agent.read_text(encoding="utf-8") + "\nExtra line.\n", encoding="utf-8")
            self.assertTrue(any("out of date" in error for error in VALIDATOR.validate(copy)))

    def test_read_only_agents_have_no_shell_on_codex(self):
        for name in VALIDATOR.READ_ONLY_AGENTS:
            text = (ROOT / f"platforms/codex/agents/{name}.toml").read_text(encoding="utf-8")
            self.assertIn("shell_tool = false", text, name)
            copilot = (ROOT / f"platforms/copilot/agents/{name}.agent.md").read_text(encoding="utf-8")
            self.assertNotIn("'execute'", copilot, name)
            self.assertNotIn("'edit'", copilot, name)

    def test_private_dry_run_material_is_absent(self):
        for path in ROOT.rglob("*"):
            if ".git" in path.parts or not path.is_file() or path.suffix not in {".md", ".json", ".py", ".toml", ".yml"}:
                continue
            if path.name == "test_bundle_validation.py":
                continue
            text = path.read_text(encoding="utf-8").lower()
            for marker in ("gymmy", "workout", "screenrove"):
                self.assertNotIn(marker, text, f"{path.relative_to(ROOT)} contains {marker}")


if __name__ == "__main__":
    unittest.main()
