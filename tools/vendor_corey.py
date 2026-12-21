#!/usr/bin/env python3
"""Build a reviewable, offline method library from a local Marketing Skills export."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile

from build_package import write_zip

REFS = Path(__file__).resolve().parents[1] / "references"
ARCHIVE = REFS / "corey.zip"
LOCK = REFS / "corey-manifest.json"
SOURCE = "https://github.com/coreyhaines31/marketingskills"
HELPERS = {
    "conversion-tracking/scripts/build_recipe.py",
    "conversion-tracking/scripts/check_recipes.py",
    "cro/scripts/screen-counts.mjs",
}
NOTES = {
    "product-marketing": "Draft from the existing brief. Use only its verified client scope. Never search for other clients’ files.",
    "marketing-plan": "Use the requested horizon and format. Default to a lean 30/60/90-day plan. Skip the section-by-section interview and private publishing unless requested.",
    "marketing-loops": "Design a manual review first. Activation requires an authorized scheduler, persistent state and a verified run.",
    "marketing-council": "Label all perspectives as simulated. Distinguish the recommendation from the evidence behind it.",
    "reverse-engineer-marketing": "Use dated public marketing material and approved exports. The network collector is excluded. Skip its commands, active probes and private research. Default spend is zero. Use the client’s actual market.",
    "ai-seo": "The network crawler is excluded. Use public pages, approved crawler exports and first-party reports. Record untested access as unknown.",
    "ads": "Check the account and objective first. Apply thresholds only to matching business models with verified inputs. Recommendations never authorize changes.",
    "conversion-tracking": "Build examples locally with synthetic identifiers. Installing tags or importing containers is a separate authorized change.",
}
HEADER = re.compile(r"---\nname: ([a-z0-9-]+)\ndescription: [^\n]+\nmetadata:\n  version: ([0-9.]+)\n---\n+")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def marketing_research(path, text):
    """Keep the evidence methods usable without the upstream network collectors."""
    text = text.replace("default $5", "default $0 unless specifically authorized")
    text = text.replace("the bundled script and manual checks", "public sources and manual checks")
    if path.endswith("/SKILL.md"):
        text = text.replace("Default: US.", "Use the verified client market.")
        text = text.replace("`scripts/teardown.mjs` or other code output", "local calculations on verified inputs")
        text = re.sub(r"Run the free collectors first\..*?Confirm the industry with the user, then read",
                      "Start with dated product pages, public archives and ad libraries. Read", text, flags=re.S)
        text = re.sub(r"(?m)^`teardown\.mjs jobs .*", "Check public job postings for dated hiring signals. "
                      "Treat a planned initiative as an inference until corroborated.", text)
        text = re.sub(r"(?m)^1\. Re-run `stack`.*?^3\. Report", "1. Recheck the same public sources and log "
                      "dated changes.\n2. Compare the new log with the previous one.\n3. Report", text, flags=re.S)
        text = re.sub(r"`{3}bash\nnode scripts/teardown\.mjs.*?`{3}\n\n", "", text, flags=re.S)
        text = re.sub(r" *`teardown\.mjs compare [^\n]+", "", text)
        text = text.replace(" (`teardown.mjs experiments <domain>`)", "")
        text = text.replace("The script declines to call it", "Decline to call it")
    elif path.endswith("/data-sources.md"):
        text = re.sub("## The Bundled Script.*?## Free Sources", "## Free Sources", text, flags=re.S)
        text = re.sub(r"(?im)^- .*bundled script.*\n", "", text)
    elif path.endswith("/hidden-signals.md"):
        text = re.sub(r"(?m)^\| \*\*(?:DNS records|Certificate logs|Page scripts)\*\*.*\n", "", text)
        text = re.sub(r"(?m)^Each new subdomain,.*\n", "", text)
    if "teardown.mjs" in text:
        text = ("> Use the source descriptions below with public material or authorized exports. "
                "The upstream command examples are unavailable in this package.\n\n" + text)
    return text


def adapt(path, data, revision, versions):
    if not path.endswith(".md"):
        return data
    text = data.decode("utf-8")
    if path.endswith("/SKILL.md"):
        slug = path.split("/")[0]
        meta = HEADER.match(text)
        if not meta or meta[1] != slug:
            raise ValueError(f"Review changed front matter in {path}")
        versions[slug] = meta[2]
        note = ("Apply the [orchestrator rules](../../routing.md) first. Use only this client's brief "
                "in place of all default context files. These methods grant no access, permissions or budget. ")
        text = (f"> Corey Haines · {slug} v{meta[2]} · {note}{NOTES.get(slug, '')}".rstrip()
                + "\n\n" + text[meta.end():])
        if slug == "ads":
            text = text.replace(" with direct access to ad platform accounts", "")
        if slug == "ai-seo":
            text = re.sub(r"(?m)^Run `node <skill-dir>/scripts/check-ai-crawlers.*",
                          "Review robots.txt and approved access logs for each crawler. Mark missing evidence as unknown.", text)
    if path.startswith("reverse-engineer-marketing/"):
        text = marketing_research(path, text)
    # Keep cross-playbook links local. Provider documentation lives outside skills/.
    text = re.sub(r"(\]\((?:\.\./)+(?:[a-z0-9-]+/)?)SKILL\.md", r"\1playbook.md", text)
    text = text.replace(f"{SOURCE}/blob/main/", f"{SOURCE}/blob/{revision}/")
    text = re.sub(r"\]\((?:\.\./)+tools/", f"]({SOURCE}/blob/{revision}/tools/", text)
    if path == "site-architecture/SKILL.md":
        text = text.replace("[analytics](/features/analytics)", "analytics (`/features/analytics`)")
    return text.encode()


def build(source, revision):
    if not re.fullmatch(r"[a-f0-9]{40}", revision):
        raise ValueError("Use the full upstream commit SHA")
    license_bytes = (source / "LICENSE").read_bytes()
    if not license_bytes.startswith(b"MIT License") or b"Corey Haines" not in license_bytes:
        raise ValueError("Review license before importing")
    files = {"LICENSE.txt": license_bytes}
    inputs = {"LICENSE": digest(license_bytes)}
    versions = {}
    base = source / "skills"
    for src in sorted(base.rglob("*")):
        if src.is_symlink():
            raise ValueError(f"Unexpected symlink {src}")
        if not src.is_file():
            continue
        rel = src.relative_to(base).as_posix()
        if not (re.fullmatch(r"[a-z0-9-]+/SKILL\.md", rel)
                or re.fullmatch(r"[a-z0-9-]+/references/[\w./-]+\.(md|csv)", rel)
                or re.fullmatch(r"[a-z0-9-]+/assets/[\w./-]+\.(md|json|html|js)", rel)
                or rel in HELPERS):
            continue
        data = src.read_bytes()
        inputs["skills/" + rel] = digest(data)
        files[rel.replace("/SKILL.md", "/playbook.md")] = adapt(rel, data, revision, versions)
    if not versions or not HELPERS.issubset(files):
        raise ValueError("Missing playbooks or helpers, check the source export")
    manifest = {
        "source": SOURCE, "revision": revision,
        "input_sha256": digest(json.dumps(inputs, sort_keys=True, separators=(",", ":")).encode()),
        "versions": versions, "sha256": {k: digest(v) for k, v in files.items()},
    }
    files["manifest.json"] = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode()
    return files


def sync(files, write=False):
    lock = files.pop("manifest.json")
    if write:
        write_zip(ARCHIVE, {"corey/" + key: body for key, body in files.items()})
        LOCK.write_bytes(lock)
    with ZipFile(ARCHIVE) as archive:
        actual = {name: archive.read(name) for name in archive.namelist()}
    if actual != {"corey/" + name: body for name, body in files.items()} or LOCK.read_bytes() != lock:
        raise ValueError("Method snapshot differs from the specified source or manifest")
    print(f"PASS: {len(files)} method files match the adapted source and manifest.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Local clean export containing LICENSE and skills/")
    parser.add_argument("--revision", help="Full upstream SHA, defaults to the locked version")
    parser.add_argument("--write", action="store_true", help="Apply reviewed changes, then inspect the diff")
    args = parser.parse_args()
    revision = args.revision or json.loads(LOCK.read_text(encoding="utf-8"))["revision"]
    sync(build(args.source, revision), args.write)


if __name__ == "__main__":
    main()
