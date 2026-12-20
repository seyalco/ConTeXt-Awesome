import json
import unittest
from pathlib import Path

import build


class TestConTeXtAwesomeRepo(unittest.TestCase):
    def test_catalog_loads_and_has_unique_ids(self):
        catalog = build.load_catalog()
        entries = catalog["entries"]
        self.assertGreaterEqual(len(entries), 20)
        ids = [e["id"] for e in entries]
        self.assertEqual(len(ids), len(set(ids)))

    def test_verify_repo_passes_zero_errors(self):
        errors = build.verify_repo()
        self.assertEqual(errors, [], f"Verification failed:\n" + "\n".join(errors))

    def test_shared_infrastructure_exists(self):
        root = build.ROOT
        for rel in (
            "AGENTS.md",
            "ASSETS.md",
            "CONTRIBUTING.md",
            "README.md",
            ".alpconfig",
            "shared/SearchPaths.ctx",
            "shared/fonts/FontsLoader.ctx",
            "shared/fonts/FallbackFonts.ctx",
        ):
            self.assertTrue((root / rel).is_file(), f"Missing required file: {rel}")

    def test_techniques_are_machine_readable(self):
        catalog = build.load_catalog()
        all_tags = set()
        for entry in catalog["entries"]:
            self.assertTrue(entry.get("techniques"), f"{entry['id']} has empty techniques")
            all_tags.update(entry["techniques"])
        for expected in ("color-emoji", "ai-qr-code", "per-page-layout", "font-goodies-lfg", "interactive-pdf-forms"):
            self.assertIn(expected, all_tags)


if __name__ == "__main__":
    unittest.main()
