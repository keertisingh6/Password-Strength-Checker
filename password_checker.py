"""Advanced command-line password analyzer powered by zxcvbn.

The tool evaluates passwords locally. It does not store or transmit them.
The original educational 7-point rubric is retained for comparison.
"""

import string
from getpass import getpass
from pathlib import Path

from zxcvbn import zxcvbn

COMMON_PASSWORD_FILE = Path(__file__).with_name("common.txt")
ZXCVBN_MAX_LENGTH = 72


def load_common_passwords(file_path=COMMON_PASSWORD_FILE):
    """Load common passwords, ignoring blank lines and letter case."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return {line.strip().casefold() for line in file if line.strip()}
    except FileNotFoundError:
        return None


def evaluate_password(password, common_passwords=None):
    """Return legacy and zxcvbn assessments without returning the password."""
    if not password:
        return {
            "valid": False,
            "score": 0,
            "strength": "Invalid",
            "advanced_score": 0,
            "advanced_strength": "Invalid",
            "common": False,
            "length": 0,
            "character_types": 0,
            "checks": {},
            "warning": "",
            "feedback": ["Enter a password; an empty password cannot be evaluated."],
            "crack_times": {},
        }

    if len(password) > ZXCVBN_MAX_LENGTH:
        return {
            "valid": False,
            "score": 0,
            "strength": "Not evaluated",
            "advanced_score": 0,
            "advanced_strength": "Not evaluated",
            "common": False,
            "length": len(password),
            "character_types": 0,
            "checks": {},
            "warning": "",
            "feedback": [
                f"For this demo, enter no more than {ZXCVBN_MAX_LENGTH} characters "
                "so the full password can be analyzed without truncation."
            ],
            "crack_times": {},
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

    # zxcvbn uses pattern matching and dictionaries to estimate guessability.
    advanced = zxcvbn(password, max_length=ZXCVBN_MAX_LENGTH)
    advanced_score = advanced["score"]
    advanced_labels = {
        0: "Very Weak",
        1: "Weak",
        2: "Fair",
        3: "Strong",
        4: "Very Strong",
    }

    # Preserve the original project's simple 7-point score.
    legacy_score = 0
    if length > 8:
        legacy_score += 1
    if length > 12:
        legacy_score += 1
    if length > 17:
        legacy_score += 1
    if length > 20:
        legacy_score += 1
    if character_types > 1:
        legacy_score += 1
    if character_types > 2:
        legacy_score += 1
    if character_types > 3:
        legacy_score += 1

    if is_common:
        legacy_score = 0

    if legacy_score < 4:
        legacy_strength = "Quite Weak"
    elif legacy_score == 4:
        legacy_strength = "Okay"
    elif legacy_score < 6:
        legacy_strength = "Pretty Good"
    else:
        legacy_strength = "Strong"

    feedback = []
    if is_common:
        feedback.append(
            "This password appears in the local common-password list. "
            "Choose a different, unique password."
        )

    if advanced.get("feedback", {}).get("warning"):
        feedback.append(advanced["feedback"]["warning"])

    feedback.extend(advanced.get("feedback", {}).get("suggestions", []))

    if length < 12:
        feedback.append("Consider using a longer passphrase of at least 12 characters.")

    if not feedback:
        feedback.append(
            "No specific weakness was detected. Use a unique password and "
            "never reuse it across accounts."
        )

    if common_passwords is None:
        feedback.insert(
            0,
            "Note: common.txt was not found, so the local common-password check was skipped.",
        )

    return {
        "valid": True,
        "score": legacy_score,
        "strength": legacy_strength,
        "advanced_score": advanced_score,
        "advanced_strength": advanced_labels[advanced_score],
        "common": is_common,
        "length": length,
        "character_types": character_types,
        "checks": checks,
        "warning": advanced.get("feedback", {}).get("warning", ""),
        "feedback": list(dict.fromkeys(feedback)),
        "crack_times": advanced.get("crack_times_display", {}),
    }


def display_result(result):
    """Print the report without revealing the entered password."""
    print("\n--- Advanced Password Security Report ---")
    if not result["valid"]:
        print("Password could not be evaluated.")
        for item in result["feedback"]:
            print(f"- {item}")
        return

    print(f"Password length: {result['length']} characters")
    print(f"Character categories used: {result['character_types']} / 4")
    print(
        f"Original project score: {result['score']} / 7 "
        f"({result['strength']})"
    )
    print(
        f"Advanced zxcvbn score: {result['advanced_score']} / 4 "
        f"({result['advanced_strength']})"
    )
    print(f"Found in local common-password list: {'Yes' if result['common'] else 'No'}")

    if result["warning"]:
        print(f"Warning: {result['warning']}")

    print("\nSuggestions:")
    for item in result["feedback"]:
        print(f"- {item}")

    if result["crack_times"]:
        print("\nEstimated attack times (modelled scenarios):")
        for scenario, estimate in result["crack_times"].items():
            label = scenario.replace("_", " ")
            print(f"- {label}: {estimate}")


def main():
    print("Advanced Password Strength Checker")
    print("Analysis runs locally. Your password is not displayed or saved.")
    password = getpass("Enter a password: ")
    result = evaluate_password(password)
    display_result(result)


if __name__ == "__main__":
    main()
