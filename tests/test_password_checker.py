import tempfile
import unittest
from pathlib import Path

from password_checker import evaluate_password, load_common_passwords


class PasswordCheckerTests(unittest.TestCase):
    def test_empty_password(self):
        result = evaluate_password("")
        self.assertEqual(result["strength"], "Invalid")
        self.assertEqual(result["score"], 0)

    def test_common_password_is_rejected_case_insensitively(self):
        result = evaluate_password("PASSWORD123", {"password123"})
        self.assertTrue(result["common"])
        self.assertEqual(result["score"], 0)

    def test_long_password_with_all_character_types(self):
        result = evaluate_password("LongExample@Password2026")
        self.assertEqual(result["score"], 7)
        self.assertEqual(result["strength"], "Strong")
        self.assertEqual(result["character_types"], 4)

    def test_feedback_mentions_missing_categories(self):
        result = evaluate_password("onlylowercaseletters", set())
        feedback = " ".join(result["feedback"])
        self.assertIn("uppercase", feedback)
        self.assertIn("number", feedback)
        self.assertIn("special character", feedback)

    def test_load_common_passwords_ignores_blank_lines_and_case(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "common.txt"
            file_path.write_text("Password123\n\nADMIN\n", encoding="utf-8")
            self.assertEqual(
                load_common_passwords(file_path),
                {"password123", "admin"},
            )


if __name__ == "__main__":
    unittest.main()
