import hashlib
import unittest

from tools.build_lua import patch


class LuaPatchTests(unittest.TestCase):
    def setUp(self):
        self.source = 'show(" Title ", "Save")\n'
        self.spec = {
            "source": "menu.lua",
            "sha256": hashlib.sha256(self.source.encode()).hexdigest(),
            "changes": [
                {"line": 1, "key": "UI_Title", "text": "Title"},
                {"line": 1, "key": "UI_Save", "text": "Save", "pass_key": True},
            ],
        }
        self.keys = {"UI_Title": "Название", "UI_Save": "Сохранить"}

    def test_spacing_fallback_and_key_argument(self):
        self.assertEqual(
            patch(self.source, self.spec, self.keys),
            'show(" " .. (getTextOrNull("UI_Title") or "Title") .. " ", '
            '(getTextOrNull("UI_Save") and "UI_Save" or "Save"))\n',
        )

    def test_changed_original(self):
        with self.assertRaisesRegex(ValueError, "Original changed"):
            patch(self.source + "-- update", self.spec, self.keys)

    def test_missing_translation(self):
        with self.assertRaisesRegex(ValueError, "UI_Save"):
            patch(self.source, self.spec, {"UI_Title": "Название"})

    def test_wrong_literal(self):
        self.spec["changes"][0]["text"] = "Other"
        with self.assertRaisesRegex(ValueError, "Unexpected literal"):
            patch(self.source, self.spec, self.keys)
