#!/usr/bin/env python3
"""Read one bundled method or inspect a decision sequence. No network or writes."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath
from zipfile import BadZipFile, ZipFile

REFS = Path(__file__).resolve().parents[1] / "references"
LIBRARY = REFS / "corey"
SNAPSHOT = REFS / "corey.zip"
SOURCE = "https://github.com/coreyhaines31/marketingskills"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def manifest():
    data = json.loads((REFS / "corey-manifest.json").read_text(encoding="utf-8"))
    if (not isinstance(data, dict) or data.get("source") != SOURCE
            or not re.fullmatch("[0-9a-f]{40}", str(data.get("revision", "")))
            or not isinstance(data.get("sha256"), dict)
            or not isinstance(data.get("versions"), dict) or not data["versions"]):
        raise ValueError("Invalid source manifest")
    return data


def check_runtime(data, name=None):
    """Verify installed routing and entry files before relying on them."""
    digests = data.get("runtime_sha256")
    if digests is None and SNAPSHOT.is_file():
        return  # A source checkout is verified by tools/verify_package.py.
    required = {"SKILL.md", "references/playbooks.md", "references/routing.md", "scripts/playbook.py"}
    if not isinstance(digests, dict) or not required.issubset(digests):
        raise ValueError("Incomplete installed runtime manifest")
    root = REFS.parent
    for key in [name] if name else digests:
        path = root / key
        if (not path.is_relative_to(root) or path.resolve() != path or not path.is_file()
                or hashlib.sha256(path.read_bytes()).hexdigest() != digests[key]):
            raise ValueError(f"Missing, redirected or changed runtime file: {key}")


def read_checked(data, name):
    """Match the exact locked path, including case, before opening anything."""
    parts = PurePosixPath(name)
    if (parts.is_absolute() or ".." in parts.parts or "\\" in name
            or name != parts.as_posix() or name not in data["sha256"]):
        raise ValueError(f"Unknown resource {name!r}")
    if LIBRARY.exists() or LIBRARY.is_symlink():
        path = LIBRARY / name
        if LIBRARY.is_symlink() or path.resolve() != path or not path.is_file():
            raise ValueError(f"Missing or redirected resource {name!r}")
        content = path.read_bytes()
    else:
        if SNAPSHOT.is_symlink() or not SNAPSHOT.is_file():
            raise ValueError("Missing or redirected playbook snapshot")
        with ZipFile(SNAPSHOT) as archive:
            item = archive.getinfo("corey/" + name)
            if item.file_size > 1024 * 1024:
                raise ValueError("Unexpected resource size")
            content = archive.read(item)
    if hashlib.sha256(content).hexdigest() != data["sha256"][name]:
        raise ValueError(f"Digest mismatch for {name}")
    return content.decode("utf-8")


def read_method(data, slug, resource="playbook.md"):
    if not SLUG.fullmatch(slug) or slug not in data["versions"]:
        raise ValueError(f"Unknown method {slug!r}. Use --list.")
    return read_checked(data, f"{slug}/{resource}")


def routes(data):
    """The human-readable Markdown table is also the command-line route index."""
    check_runtime(data, "references/routing.md")
    result = {}
    for line in (REFS / "routing.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("| `"):
            continue
        key, methods, rule = (field.strip() for field in line.strip("|").split("|"))
        key = key.strip("`")
        ids = [step.strip().strip("`") for step in methods.split("→")]
        if (not SLUG.fullmatch(key) or key in result or not rule or len(set(ids)) != len(ids)
                or any(step not in data["versions"] for step in ids)):
            raise ValueError(f"Invalid route {key}")
        result[key] = {"steps": ids, "decision": rule}
    if not result:
        raise ValueError("No routes found")
    return result


def route(data, key):
    index = routes(data)
    if key not in index:
        raise ValueError("Choose a route from " + ", ".join(index))
    steps = []
    for slug in index[key]["steps"]:
        read_method(data, slug)
        step = {"id": slug, "version": data["versions"][slug],
                "command": f"python3 scripts/playbook.py {slug}"}
        member = f"corey/{slug}/playbook.md"
        if LIBRARY.is_dir():
            step["path"] = "references/" + member
        else:
            step.update(path="references/corey.zip", member=member)
        steps.append(step)
    return {"route": key, "decision": index[key]["decision"], "conditional_steps": steps,
            "scope": "Read only the steps you need. No authorization or action is implied."}


def verify(data):
    check_runtime(data)
    if LIBRARY.exists():
        files = {path.relative_to(LIBRARY).as_posix() for path in LIBRARY.rglob("*")
                 if path.is_file() and "__pycache__" not in path.parts}
    else:
        with ZipFile(SNAPSHOT) as archive:
            names = archive.namelist()
        files = {name.removeprefix("corey/") for name in names if name.startswith("corey/")}
        if len(files) != len(names):
            raise ValueError("Unexpected archive layout")
    expected = set(data["sha256"])
    if files != expected:
        raise ValueError(f"Unexpected or missing resources: {sorted(files ^ expected)}")
    if "Copyright (c) 2025 Corey Haines" not in read_checked(data, "LICENSE.txt"):
        raise ValueError("Check the imported license")
    for name in sorted(data["sha256"]):
        read_checked(data, name)
    catalog = (REFS / "playbooks.md").read_text(encoding="utf-8")
    entries = re.findall(r"^\| \[([a-z0-9-]+)\]\(([^)]+)\)", catalog, flags=re.M)
    slugs = [slug for slug, _ in entries]
    paths = sorted(name.split("/")[0] for name in files if name.endswith("/playbook.md"))
    if sorted(slugs) != paths or paths != sorted(data["versions"]):
        raise ValueError("Each method needs one catalog link and one version")
    for slug, target in entries:
        local = f"corey/{slug}/playbook.md"
        upstream = f"{SOURCE}/blob/{data['revision']}/skills/{slug}/SKILL.md"
        if target != (local if "runtime_sha256" in data else upstream):
            raise ValueError(f"Incorrect catalog destination for {slug}")
        method = read_method(data, slug)
        if not method.startswith(f"> Corey Haines · {slug} v{data['versions'][slug]} ·"):
            raise ValueError(f"Missing or stale attribution for {slug}")
    index = routes(data)
    for key in index:
        route(data, key)
    checked = f"{len(data['sha256'])} library files"
    if "runtime_sha256" in data:
        checked += f" and {len(data['runtime_sha256'])} runtime files"
    return f"PASS: {len(paths)} methods, {len(index)} routes, {checked} verified."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--list", action="store_true", help="List method versions and available routes")
    group.add_argument("--files", metavar="METHOD", help="List supporting resources for one method")
    group.add_argument("--route", metavar="NAME", help="Show conditional steps for one request")
    group.add_argument("--check", action="store_true", help="Verify inventory, routes, versions and file digests")
    parser.add_argument("method", nargs="?")
    parser.add_argument("resource", nargs="?", default="playbook.md")
    args = parser.parse_args()
    if args.method and any((args.list, args.route, args.files, args.check)):
        parser.error("Choose one command")
    try:
        data = manifest()
        if args.check:
            print(verify(data))
        elif args.list:
            print("Routes:", ", ".join(routes(data)))
            for slug, version in sorted(data["versions"].items()):
                print(f"{slug} v{version}")
        elif args.files:
            read_method(data, args.files)
            for path in sorted(data["sha256"]):
                if path.startswith(args.files + "/"):
                    print(path.split("/", 1)[1])
        elif args.route:
            print(json.dumps(route(data, args.route), ensure_ascii=False, indent=2))
        elif args.method:
            sys.stdout.write(read_method(data, args.method, args.resource))
        else:
            parser.print_help()
    except (OSError, ValueError, KeyError, TypeError, BadZipFile) as exc:
        print(f"Cannot load playbook: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
