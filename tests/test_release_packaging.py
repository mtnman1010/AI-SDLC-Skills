"""Release ZIPs must preserve install paths and exclude private/unapproved files."""

import importlib.util
from pathlib import Path
import tempfile
import subprocess
import sys
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]


class ReleasePackaging(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        script = ROOT / "scripts/package_release.py"
        if not script.is_file():
            raise AssertionError("Release packager is not implemented")
        spec = importlib.util.spec_from_file_location("package_release", script)
        cls.packager = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.packager)

    def test_archive_preserves_hidden_manifest_and_excludes_private_files(self):
        with tempfile.TemporaryDirectory(prefix="sdlc-release-") as temp:
            fixture = Path(temp) / "source"
            for relative, value in {
                "README.md": "public",
                "LICENSE": "public",
                ".claude-plugin/plugin.json": "{}",
                "skills/example/SKILL.md": "public",
                "tests/test_example.py": "public",
                "skills/example/.env": "private",
                "skills/example/secret.key": "private",
                "skills/example/__pycache__/cache.pyc": "private",
                ".git/config": "private",
                ".claude/settings.local.json": "private",
                "private-project/design.png": "private",
                "notes.txt": "private",
                "dist/old.zip": "private",
            }.items():
                path = fixture / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(value, encoding="utf-8")
            archive = Path(temp) / "release.zip"
            self.packager.build_archive(fixture, archive)
            with zipfile.ZipFile(archive) as package:
                names = set(package.namelist())
                self.assertEqual(names, {
                    "AI-SDLC-Skills/README.md", "AI-SDLC-Skills/LICENSE",
                    "AI-SDLC-Skills/.claude-plugin/plugin.json",
                    "AI-SDLC-Skills/skills/example/SKILL.md",
                    "AI-SDLC-Skills/tests/test_example.py",
                })
                self.assertIsNone(package.testzip())

    def test_existing_release_is_never_overwritten(self):
        with tempfile.TemporaryDirectory(prefix="sdlc-release-") as temp:
            root = Path(temp) / "source"
            root.mkdir()
            (root / "README.md").write_text("source", encoding="utf-8")
            archive = Path(temp) / "existing.zip"
            archive.write_bytes(b"preserve me")
            with self.assertRaises(FileExistsError):
                self.packager.build_archive(root, archive)
            self.assertEqual(archive.read_bytes(), b"preserve me")

    def test_cli_refuses_existing_checksum_before_creating_archive(self):
        with tempfile.TemporaryDirectory(prefix="sdlc-release-") as temp:
            archive = Path(temp) / "new.zip"
            checksum = archive.with_suffix(".zip.sha256")
            checksum.write_text("preserve prior receipt", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-B", str(ROOT / "scripts/package_release.py"), "--output", str(archive)],
                capture_output=True, text=True, check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(archive.exists(), "A conflicting checksum must not leave a new archive")
            self.assertEqual(checksum.read_text(encoding="utf-8"), "preserve prior receipt")

    def test_symlink_cannot_pull_files_from_outside_source(self):
        with tempfile.TemporaryDirectory(prefix="sdlc-release-") as temp:
            root = Path(temp) / "source"
            (root / "skills").mkdir(parents=True)
            secret = Path(temp) / "private.md"
            secret.write_text("must stay outside", encoding="utf-8")
            try:
                (root / "skills/linked.md").symlink_to(secret)
            except (OSError, NotImplementedError):
                self.skipTest("This OS/account does not permit creating symlinks")
            with self.assertRaises(ValueError):
                self.packager.build_archive(root, Path(temp) / "release.zip")


if __name__ == "__main__":
    unittest.main()
