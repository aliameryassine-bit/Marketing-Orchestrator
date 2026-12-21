#!/usr/bin/env python3
"""Check repository links, compare every release file and exercise the offline reader."""
import posixpath
import re
import subprocess
import sys
from pathlib import PurePosixPath
from urllib.parse import unquote, urlsplit
from zipfile import BadZipFile

from build_package import ROOT, SKILL, package_files, read_zip


def links(files):
    targets = set(files)
    targets.update(str(parent) for name in files for parent in PurePosixPath(name).parents)
    count = 0
    for name, body in files.items():
        if not name.endswith(".md"):
            continue
        source = re.sub(r"`{3}.*?`{3}", "", body.decode("utf-8"), flags=re.S)
        for target in re.findall(r'!?\[[^\]]*\]\(([^\s)]+)(?:\s+"[^"]*")?\)', source):
            parts = urlsplit(target.strip("<>"))
            if parts.scheme or parts.netloc or not parts.path:
                continue
            path = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(parts.path)))
            if path not in targets:
                raise ValueError(f"Broken local link in {name}: {target}")
            count += 1
    return count


def main():
    release = read_zip(ROOT / "skill.zip")
    expected = package_files()
    if set(expected) != set(release):
        raise ValueError(f"Package inventory differs: {sorted(set(expected) ^ set(release))[:5]}")
    for name, body in expected.items():
        if body != release[name]:
            raise ValueError(f"Archive/source mismatch: {name}")
    repository = {}
    for p in ROOT.rglob("*"):
        if (p.is_file() and not p.is_symlink() and ".git" not in p.parts
                and not (ROOT / "references/corey") in p.parents):
            repository[p.relative_to(ROOT).as_posix()] = p.read_bytes() if p.suffix == ".md" else b""
    installed = {name.removeprefix(SKILL + "/"): body for name, body in release.items()}
    print(f"PASS: {len(release)} packaged files match the offline build.")
    print(f"PASS: {links(repository)} repository and {links(installed)} packaged Markdown links resolve.")
    result = subprocess.run([sys.executable, "-B", str(ROOT / "tools/test_integration.py")])
    if result.returncode:
        return result.returncode
    print("No marketing accounts, external approvals or campaign outcomes were tested.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, BadZipFile) as exc:
        print("FAIL:", exc, file=sys.stderr)
        raise SystemExit(1)
