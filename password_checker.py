"""Command-line password strength checker.

This is an educational tool. It does not estimate real-world crack time or
check passwords against online breach databases.
"""

import string
from getpass import getpass
from pathlib import Path

COMMON_PASSWORD_FILE = Path(__file__).with_name("common.txt")


def load_common_passwords(file_path=COMMON_PASSWORD_FILE):
    """Load common passwords, ignoring blank lines and letter case."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return {line.strip().casefold() for line in file if line.strip()}
    except FileNotFoundError:
        return None


def evaluate_password(password, common_passwords=None):
    """Return a score, strength label, detected features, and improvement tips."""
    if not password:
        return {
            "score": 0,
            "strength": "Invalid",
            "common": False,
            "length": 0,
            "character_types": 0,
            "checks": {},
            "feedback": ["Enter a password; an empty password cannot be evaluated."],
        }

    checks = {
        "uppercase": any(char in string.ascii_uppercase for char in password),
        "lowercase": any(char in string.ascii_lowercase for char in password),
        "numbers": any(char in string.digits for char in password),
        "special": any(char in string.punctuation for char in password),
    }
    length = len(password)
    character_types = sum(checks.values())

    if common_passwords is None:
        common_passwords = load_common_passwords()

    is_common = (
        common_passwords is not None
        and password.casefold() in common_passwords
    )

    feedback = []
    if is_common:
        feedback.append(
            "This password appears in the local common-password list. "
            "Choose a different, unique password."
        )
        return {
            "score": 0,
            "strength": "Very Weak",
            "common": True,
            "length": length,
            "character_types": character_types,
            "checks": checks,
            "feedback": feedback,
        }

    # Length contributes up to 4 points, preserving the original project rubric.
    score = 0
    if length > 8:
        score += 1
    if length > 12:
        score += 1
    if length > 17:
        score += 1
    if length > 20:
        score += 1

    # Character variety contributes up to 3 points.
    if character_types > 1:
        score += 1
    if character_types > 2:
        score += 1
    if character_types > 3:
        score += 1

    if length < 12:
        feedback.append("Use at least 12 characters; a longer passphrase is even better.")
    if not checks["uppercase"]:
        feedback.append("Add an uppercase letter (A–Z).")
    if not checks["lowercase"]:
        feedback.append("Add a lowercase letter (a–z).")
    if not checks["numbers"]:
        feedback.append("Consider including a number (0–9).")
    if not checks["special"]:
        feedback.append("Consider including a special character (for example, ! or #).")
    if not feedback:
        feedback.append("Good mix of length and character types. Keep it unique and do not reuse it.")

    if score < 4:
        strength = "Quite Weak"
    elif score == 4:
        strength = "Okay"
    elif score < 6:
        strength = "Pretty Good"
    else:
        strength = "Strong"

    if common_passwords is None:
        feedback.insert(
            0,
            "Note: common.txt was not found, so the common-password check was skipped.",
        )

    return {
        "score": score,
        "strength": strength,
        "common": False,
        "length": length,
        "character_types": character_types,
        "checks": checks,
        "feedback": feedback,
    }


def display_result(result):
    """Print the evaluation without printing the password itself."""
    print("\n--- Password Strength Report ---")
    print(f"Password length: {result['length']} characters")
    print(f"Character categories used: {result['character_types']} / 4")
    print(f"Strength: {result['strength']}")
    print(f"Score: {result['score']} / 7")
    print("\nFeedback:")
    for item in result["feedback"]:
        print(f"- {item}")


def main():
    print("Password Strength Checker")
    print("Your password is evaluated locally and is not displayed.")
    password = getpass("Enter a password: ")
    result = evaluate_password(password)
    display_result(result)


if __name__ == "__main__":
    main()
