"""Create an allowlisted source ZIP; no publication, installs or Git operations."""

import argparse
import hashlib
from pathlib import Path
import zipfile


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = "AI-SDLC-Skills"
ALLOWED_ROOTS = {
    "README.md", "LICENSE", ".gitignore", ".gitattributes", ".claude-plugin",
    ".codex-plugin", ".cursor-plugin", "gemini-extension.json", "plugin.json",
    "AGENTS.md", "CLAUDE.md", "GEMINI.md", "CHANGELOG.md", "CONTRIBUTING.md",
    ".github", "agents", "skills", "platforms", "examples", "scripts", "tests", "evaluations",
}
BLOCKED_PARTS = {".git", "__pycache__", ".pytest_cache", ".venv", "venv", "node_modules"}
BLOCKED_SUFFIXES = {".pyc", ".pyo", ".pem", ".key", ".p12", ".pfx", ".jks", ".keystore", ".zip"}


def build_archive(root: Path, destination: Path) -> Path:
    root = Path(root).resolve(strict=True)
    destination = Path(destination).absolute()
    if destination.exists():
        raise FileExistsError(f"Refusing to overwrite {destination}")
    selected = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if relative.parts[0] not in ALLOWED_ROOTS or any(part in BLOCKED_PARTS for part in relative.parts):
            continue
        if path.is_symlink() or not path.resolve().is_relative_to(root):
            raise ValueError(f"Release source cannot contain linked/external paths: {relative}")
        if not path.is_file():
            continue
        if path.name == ".env" or path.name.startswith(".env.") or path.suffix.lower() in BLOCKED_SUFFIXES:
            continue
        selected.append((path, relative))
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "x", compression=zipfile.ZIP_DEFLATED) as package:
        for path, relative in selected:
            package.write(path, Path(PACKAGE_ROOT) / relative)
    with zipfile.ZipFile(destination) as package:
        failed = package.testzip()
        if failed is not None:
            raise ValueError(f"ZIP integrity check failed: {failed}")
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    checksum = args.output.absolute().with_suffix(args.output.suffix + ".sha256")
    if checksum.exists():
        parser.error(f"Refusing to overwrite existing checksum {checksum}")
    # Validate source before writing a release. This is a structural check,
    # not a substitute for tests or a live platform smoke test.
    from validate_bundle import validate
    errors = validate(ROOT)
    if errors:
        parser.error("\n".join(errors))
    archive = build_archive(ROOT, args.output)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    with checksum.open("x", encoding="utf-8") as output:
        output.write(f"{digest}  {archive.name}\n")
    print(f"Created {archive}\nSHA256 {digest}")


if __name__ == "__main__":
    main()
