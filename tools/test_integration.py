"""Offline release tests. Exercise real bundled files without live marketing accounts."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

from build_package import ROOT, SKILL, read_zip, safe_name, write_zip


def load_reader(root):
    spec = importlib.util.spec_from_file_location("reader", root / "scripts/playbook.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class IntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.base = Path(cls.temp.name)
        cls.root = cls.base / SKILL
        for path, data in read_zip(ROOT / "skill.zip").items():
            dest = cls.base / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
        cls.reader = load_reader(cls.root)
        cls.lock = cls.reader.manifest()

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def cli(self, root, *args, status=0):
        proc = subprocess.run([sys.executable, "-B", str(root / "scripts/playbook.py"), *args],
                              cwd=self.base, capture_output=True, encoding="utf-8")
        self.assertEqual(proc.returncode, status, proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)
        return proc.stdout

    def test_only_one_entry_and_no_archives_in_release(self):
        self.assertEqual(list(self.root.rglob("SKILL.md")), [self.root / "SKILL.md"])
        self.assertFalse(list(self.root.rglob("*.zip")))
        self.assertFalse(list(self.root.rglob("evals")))

    def test_inventory_and_license(self):
        names = self.lock["sha256"]
        self.assertEqual(len(self.lock["versions"]), 53)
        self.assertEqual(sum("/references/" in p for p in names), 305)
        self.assertEqual(sum("/assets/" in p for p in names), 63)
        self.assertEqual(sum("/scripts/" in p for p in names), 3)
        self.assertTrue(self.reader.read_checked(self.lock, "LICENSE.txt").startswith("MIT License"))
        self.assertNotIn("teardown.mjs", self.reader.read_method(self.lock, "reverse-engineer-marketing"))
        self.assertNotIn("with direct access", self.reader.read_method(self.lock, "ads"))

    def test_all_methods_have_an_offline_link_and_content(self):
        catalog = (self.root / "references/playbooks.md").read_text(encoding="utf-8")
        self.assertNotIn("https://", catalog)
        for slug in self.lock["versions"]:
            with self.subTest(method=slug):
                self.assertEqual(catalog.count(f"[{slug}](corey/{slug}/playbook.md)"), 1)
                method = self.reader.read_method(self.lock, slug)
                self.assertIn("orchestrator rules", method)
                self.assertGreater(len(method), 1000)

    def test_scenario_sequences(self):
        cases = {
            "new-client": "product-marketing analytics marketing-plan",
            "views-no-sales": "analytics conversion-tracking cro offers ads",
            "whatsapp-leads": "revops conversion-tracking sms",
            "competitor-growth": "competitor-profiling reverse-engineer-marketing ab-testing",
            "search-visibility": "seo-audit ai-seo content-strategy",
            "paid-pilot": "conversion-tracking ads ad-creative ab-testing",
            "revenue-gap": "analytics conversion-tracking attribution",
            "landing-page": "cro copywriting copy-editing ab-testing",
            "activation": "signup onboarding emails",
            "retention": "churn-prevention customer-research emails",
            "reel": "social video",
            "launch-plan": "product-marketing offers launch",
            "weekly-review": "analytics marketing-loops",
        }
        self.assertEqual(set(cases), set(self.reader.routes(self.lock)))
        for key, order in cases.items():
            with self.subTest(key=key):
                steps = self.reader.route(self.lock, key)["conditional_steps"]
                self.assertEqual([s["id"] for s in steps], order.split())
                self.assertTrue(all((self.root / step["path"]).is_file() for step in steps))

    def test_checkout_and_install_routes_open_identical_methods(self):
        source = load_reader(ROOT)
        lock = source.manifest()
        # Exercise the compressed layout even when a contributor has unpacked it too.
        with patch.object(source, "LIBRARY", self.base / "not-expanded"), ZipFile(source.SNAPSHOT) as z:
            for key in source.routes(lock):
                archived = source.route(lock, key)["conditional_steps"]
                expanded = self.reader.route(self.lock, key)["conditional_steps"]
                self.assertEqual(len(archived), len(expanded))
                for raw, local in zip(archived, expanded):
                    with self.subTest(key=key, method=raw["id"]):
                        self.assertEqual(ROOT / raw["path"], source.SNAPSHOT)
                        self.assertEqual(z.read(raw["member"]), (self.root / local["path"]).read_bytes())
                        self.assertEqual(raw["command"], local["command"])
                        self.assertEqual(raw["command"], "python3 scripts/playbook.py " + local["id"])
                        self.assertNotIn("member", local)

    def test_installed_route_deletion_and_reordering_are_detected(self):
        file = self.root / "references/routing.md"
        original = file.read_bytes()
        lines = original.splitlines(keepends=True)
        try:
            for bad in (b"".join(row for row in lines if not row.startswith(b"| `new-client`")),
                        original.replace("`cro` → `offers`".encode(), "`offers` → `cro`".encode(), 1)):
                self.assertNotEqual(bad, original)
                file.write_bytes(bad)
                self.cli(self.root, "--check", status=1)
                self.cli(self.root, "--route", "views-no-sales", status=1)
        finally:
            file.write_bytes(original)

    def test_catalog_link_to_wrong_existing_file_is_rejected(self):
        file = self.root / "references/playbooks.md"
        original = file.read_bytes()
        try:
            file.write_bytes(original.replace(b"corey/ads/playbook.md", b"corey/social/playbook.md"))
            self.cli(self.root, "--check", status=1)
        finally:
            file.write_bytes(original)

    def test_runtime_covers_all_non_vendor_files(self):
        expected = {p.relative_to(self.root).as_posix() for p in self.root.rglob("*")
                    if p.is_file() and self.reader.LIBRARY not in p.parents
                    and "__pycache__" not in p.parts}
        self.assertEqual(set(self.lock["runtime_sha256"]), expected - {"references/corey-manifest.json"})
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            self.reader.check_runtime(dict(self.lock, runtime_sha256={}))

    def test_tracking_before_spend(self):
        steps = json.loads(self.cli(self.root, "--route", "views-no-sales"))["conditional_steps"]
        ids = [step["id"] for step in steps]
        self.assertLess(ids.index("conversion-tracking"), ids.index("ads"))
        self.assertNotIn("marketing-plan", ids)

    def test_real_resource_from_source_and_installed_package(self):
        for root in (ROOT, self.root):
            self.assertIn("53 methods", self.cli(root, "--check"))
            self.assertIn("references/form.md", self.cli(root, "--files", "cro"))
            self.assertIn("marketing-loops", self.cli(root, "--list"))
            self.assertIn("Meta Decision System", self.cli(root, "ads", "references/meta-decision-system.md"))
            self.assertIn("WhatsApp", self.cli(root, "sms", "references/whatsapp.md"))

    def test_unknown_method_route_and_path_escape(self):
        for args in (("bad-name",), ("--route", "bad-name"), ("../ads",),
                     ("cro", "../ads/playbook.md"), ("cro", "/etc/passwd"),
                     ("cro", "references\\form.md"), ("cro", "references/./form.md")):
            with self.subTest(args=args):
                self.assertEqual(self.cli(self.root, *args, status=1), "")

    def test_modified_resource_is_rejected(self):
        lock = dict(self.lock, sha256=dict(self.lock["sha256"]))
        lock["sha256"]["analytics/playbook.md"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "Digest mismatch"):
            self.reader.route(lock, "revenue-gap")

    def test_missing_resource_fails_without_fallback(self):
        with patch.object(self.reader, "LIBRARY", self.base):
            with self.assertRaisesRegex(ValueError, "Missing"):
                self.reader.read_method(self.lock, "ads")

    def test_path_validation(self):
        for name in ("/abs", "../../target", "x//file", "x\\file", "a/../b", "C:/file"):
            self.assertFalse(safe_name(name))
        badzip = self.base / "bad.zip"
        with ZipFile(badzip, "w") as archive:
            archive.writestr("a.md", "one")
            archive.writestr("A.md", "two")
        with self.assertRaisesRegex(ValueError, "duplicate"):
            read_zip(badzip)

    def test_repeatable_archive_order_and_timestamps(self):
        a, b = self.base / "a.zip", self.base / "b.zip"
        write_zip(a, {"z": b"last", "a": b"first"})
        write_zip(b, {"a": b"first", "z": b"last"})
        self.assertEqual(a.read_bytes(), b.read_bytes())


if __name__ == "__main__":
    unittest.main(verbosity=2)
