#!/usr/bin/env python3
"""Build a self-contained, single-entry skill with no nested archives."""
import hashlib
import json
import re
import stat
from pathlib import Path, PurePosixPath
from tempfile import NamedTemporaryFile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = "marketing-orchestrator"
SOURCE = "https://github.com/coreyhaines31/marketingskills"
# Allow only the runtime files. Client data and incidental local files never enter the ZIP.
RUNTIME = (
    "SKILL.md", "agents/openai.yaml", "scripts/gate_check.py", "scripts/test_gate_check.py",
    "scripts/playbook.py", "references/corey-manifest.json", "references/execution-gates.md",
    "references/intake-state.md", "references/loops-reporting.md", "references/playbooks.md",
    "references/quality-rollout.md", "references/research-measurement.md", "references/routing.md",
    "references/scenario-checks.md", "references/templates.md",
)


def safe_name(name):
    parts = PurePosixPath(name)
    return (not parts.is_absolute() and ".." not in parts.parts and parts.as_posix() == name
            and re.fullmatch(r"[a-zA-Z0-9_./-]+", name) is not None)


def read_zip(path):
    files = {}
    seen = set()
    with ZipFile(path) as archive:
        if sum(item.file_size for item in archive.infolist()) > 32 * 1024 * 1024:
            raise ValueError(f"Unexpected expanded size for {path.name}")
        for item in archive.infolist():
            name = item.filename
            if (not safe_name(name) or name.casefold() in seen or item.is_dir()
                    or stat.S_ISLNK(item.external_attr >> 16)):
                raise ValueError(f"Unsafe or duplicate path in {path.name}: {name}")
            seen.add(name.casefold())
            files[name] = archive.read(item)
    return files


def write_zip(path, files):
    with NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temp = Path(handle.name)
    try:
        with ZipFile(temp, "w") as archive:
            for name, body in sorted(files.items()):
                entry = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                entry.create_system = 3
                entry.external_attr = (stat.S_IFREG | 0o644) << 16
                archive.writestr(entry, body, compress_type=ZIP_DEFLATED, compresslevel=9)
        if read_zip(temp) != files:
            raise ValueError("ZIP round trip failed")
        temp.chmod(0o644)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def package_files():
    files = {}
    for name in RUNTIME:
        path = ROOT / name
        if path.resolve() != path:
            raise ValueError(f"Unexpected redirected path {name}")
        files[name] = path.read_bytes()
    lock = json.loads(files["references/corey-manifest.json"])
    if lock["source"] != SOURCE or not re.fullmatch(r"[a-f0-9]{40}", lock["revision"]):
        raise ValueError("Invalid upstream source or revision")
    vendor = read_zip(ROOT / "references/corey.zip")
    expected = {"corey/" + key: value for key, value in lock["sha256"].items()}
    if not expected or set(vendor) != set(expected):
        raise ValueError("Snapshot and manifest have different file lists")
    for name, content in vendor.items():
        if hashlib.sha256(content).hexdigest() != expected[name]:
            raise ValueError("Snapshot differs from manifest: " + name)
        files["references/" + name] = content

    # Repository links let readers inspect the source. Installed links work offline.
    catalog = files["references/playbooks.md"].decode()
    base = f"{SOURCE}/blob/{lock['revision']}"
    for slug in lock["versions"]:
        link = f"[{slug}]({base}/skills/{slug}/SKILL.md)"
        if catalog.count(link) != 1:
            raise ValueError(f"Check the catalog link for {slug}")
        catalog = catalog.replace(link, f"[{slug}](corey/{slug}/playbook.md)")
    catalog = catalog.replace(f"]({base}/LICENSE)", "](corey/LICENSE.txt)")
    files["references/playbooks.md"] = catalog.encode()
    # Bind the localized catalog, routing rules and other runtime files to this
    # installation. The checkout's upstream manifest stays independently reproducible.
    lock["runtime_sha256"] = {
        name: hashlib.sha256(files[name]).hexdigest()
        for name in RUNTIME if name != "references/corey-manifest.json"
    }
    files["references/corey-manifest.json"] = (json.dumps(lock, indent=2, sort_keys=True) + "\n").encode()
    if [p for p in files if PurePosixPath(p).name.lower() == "skill.md"] != ["SKILL.md"]:
        raise ValueError("The package must have exactly one skill entry point")
    return {f"{SKILL}/{name}": body for name, body in files.items()}


if __name__ == "__main__":
    bundle = package_files()
    write_zip(ROOT / "skill.zip", bundle)
    print(f"Built skill.zip with {len(bundle)} files.")
