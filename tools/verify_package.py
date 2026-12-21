#!/usr/bin/env python3
"""Verify the published skill archive against source and check local Markdown links.

This checks release consistency. It does not install the skill or test live accounts.
Run from any directory: python3 tools/verify_package.py
"""
import re
import sys
import zipfile
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "marketing-orchestrator"
SKILL_DIRS = ("agents", "references", "scripts")


def main():
    errors = []
    expected = {"SKILL.md": ROOT / "SKILL.md"}
    for folder in SKILL_DIRS:
        for path in (ROOT / folder).rglob("*"):
            if path.is_file() and "__pycache__" not in path.parts and path.suffix not in {".pyc", ".pyo"}:
                expected[path.relative_to(ROOT).as_posix()] = path

    try:
        with zipfile.ZipFile(ROOT / "skill.zip") as archive:
            bad = archive.testzip()
            if bad:
                errors.append("Archive integrity check failed: " + bad)
            contents = {}
            for entry in archive.infolist():
                if entry.is_dir():
                    continue
                name = PurePosixPath(entry.filename)
                if name.is_absolute() or ".." in name.parts or name.parts[0] != SKILL_NAME:
                    errors.append("Unexpected archive path: " + entry.filename)
                    continue
                relative = PurePosixPath(*name.parts[1:]).as_posix()
                if relative in contents:
                    errors.append("Duplicate archive entry: " + relative)
                contents[relative] = entry
            if set(contents) != set(expected):
                for missing in sorted(set(expected) - set(contents)):
                    errors.append("Missing from archive: " + missing)
                for extra in sorted(set(contents) - set(expected)):
                    errors.append("Unexpected in archive: " + extra)
            for name in sorted(set(contents) & set(expected)):
                if archive.read(contents[name]) != expected[name].read_bytes():
                    errors.append("Archive/source mismatch: " + name)
    except (OSError, zipfile.BadZipFile) as exc:
        errors.append(str(exc))

    link_count = 0
    markdown_files = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)
    for path in markdown_files:
        # Links in prose only; fenced examples may intentionally contain placeholders.
        source = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
        for target in re.findall(r"!?\[[^\]]*\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)", source):
            parts = urlsplit(target.strip("<>"))
            if parts.scheme or parts.netloc or not parts.path:
                continue
            link_count += 1
            resolved = (path.parent / unquote(parts.path)).resolve()
            if not resolved.is_relative_to(ROOT) or not resolved.exists():
                errors.append(f"Broken local link in {path.relative_to(ROOT)}: {target}")

    if errors:
        for error in errors:
            print("FAIL: " + error, file=sys.stderr)
        return 1
    print(f"PASS: {len(expected)} packaged files match source byte for byte.")
    print(f"PASS: {link_count} local Markdown links resolve across {len(markdown_files)} documents.")
    print("Live account access, authorization and marketing outcomes are outside this check.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
