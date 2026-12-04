import tempfile
import unittest
from pathlib import Path

from password_checker import evaluate_password, load_common_passwords


class PasswordCheckerTests(unittest.TestCase):
    def test_empty_password_is_invalid(self):
        result = evaluate_password("")
        self.assertFalse(result["valid"])
        self.assertEqual(result["strength"], "Invalid")

    def test_password_over_limit_is_not_silently_truncated(self):
        result = evaluate_password("A" * 73)
        self.assertFalse(result["valid"])
        self.assertIn("no more than 72", result["feedback"][0])

    def test_common_password_is_flagged_case_insensitively(self):
        result = evaluate_password("PASSWORD123", {"password123"})
        self.assertTrue(result["common"])
        self.assertEqual(result["score"], 0)
        self.assertIn(result["advanced_score"], range(5))

    def test_long_random_looking_password_gets_advanced_assessment(self):
        result = evaluate_password("vR8!qL2#zP9@tM4$wX6&nB1")
        self.assertTrue(result["valid"])
        self.assertIn(result["advanced_score"], range(5))
        self.assertIn(result["advanced_strength"], {
            "Very Weak", "Weak", "Fair", "Strong", "Very Strong"
        })

    def test_predictable_sequence_receives_feedback_or_low_score(self):
        result = evaluate_password("qwerty123")
        self.assertTrue(result["valid"])
        self.assertTrue(
            result["advanced_score"] <= 2
            or bool(result["warning"])
            or bool(result["feedback"])
        )

    def test_report_data_does_not_include_raw_password(self):
        password = "UniqueTestPass!9382"
        result = evaluate_password(password, set())
        self.assertNotIn(password, str(result))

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
