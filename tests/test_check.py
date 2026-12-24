import tempfile
import unittest
from pathlib import Path

from tools.check import check_mods, check_tracked_paths, check_translations

VALID = """name = "Example"
version = "0.1.0"
source_workshop_id = "1234567890"
game_build = "42.23"
"""


class ProjectChecks(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.mods = self.root / "mods"
        self.mods.mkdir()

    def make_mod(self, metadata=VALID):
        folder = self.mods / "example-mod"
        folder.mkdir()
        (folder / "mod.toml").write_text(metadata, encoding="utf-8")
        for name in ("README.md", "CHANGELOG.md"):
            (folder / name).write_text("# Example\n", encoding="utf-8")
        (folder / "translations").mkdir()
        return folder

    def test_empty_collection(self):
        self.assertEqual(check_mods(self.root), [])

    def test_valid_metadata(self):
        self.make_mod()
        self.assertEqual(check_mods(self.root), [])

    def test_invalid_version_and_id(self):
        self.make_mod(VALID.replace("0.1.0", "latest").replace("1234567890", "abc"))
        errors = check_mods(self.root)
        self.assertTrue(any("invalid version" in error for error in errors))
        self.assertTrue(any("invalid source_workshop_id" in error for error in errors))

    def test_same_workshop_id(self):
        self.make_mod(VALID + 'translation_workshop_id = "1234567890"\n')
        self.assertTrue(any("already used" in error for error in check_mods(self.root)))

    def test_reused_workshop_id(self):
        self.make_mod()
        folder = self.mods / "second-mod"
        folder.mkdir()
        (folder / "mod.toml").write_text(VALID, encoding="utf-8")
        self.assertTrue(any("already used" in error for error in check_mods(self.root)))

    def test_missing_manifest(self):
        (self.mods / "example-mod").mkdir()
        self.assertTrue(check_mods(self.root))

    def test_missing_changelog(self):
        folder = self.make_mod()
        (folder / "CHANGELOG.md").unlink()
        self.assertTrue(any("missing CHANGELOG.md" in error for error in check_mods(self.root)))

    def test_json(self):
        folder = self.make_mod()
        path = folder / "translations" / "example.json"
        path.write_text('{"key": "Привет, %1!"}', encoding="utf-8")
        self.assertEqual(check_translations(self.root), [])
        path.write_text('{"key": "a", "key": "b"}', encoding="utf-8")
        self.assertIn("duplicate JSON key", check_translations(self.root)[0])
        path.write_text('{"key": NaN}', encoding="utf-8")
        self.assertTrue(check_translations(self.root))

    def test_contribution_json(self):
        folder = self.root / "contributions" / "example-mod"
        folder.mkdir(parents=True)
        (folder / "Sandbox.json").write_text('{"key": "Перевод"}', encoding="utf-8")
        self.assertEqual(check_translations(self.root), [])
        self.assertEqual(check_mods(self.root), [])
        (folder / "Sandbox.json").write_text('{"key": 1, "key": 2}', encoding="utf-8")
        self.assertIn("duplicate JSON key", check_translations(self.root)[0])

    def test_local_directories(self):
        errors = check_tracked_paths(
            ["upstream/mod.lua", "dist/mod.zip", "work/strings.json", "docs/DEVELOPMENT.md"]
        )
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
