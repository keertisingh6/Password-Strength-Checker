# Password Strength Checker

A Python command-line project that gives a simple password-strength score and actionable feedback. It checks password length, character variety, and exact matches against a local list of common passwords.

## Features

- Checks uppercase letters, lowercase letters, digits, and special characters.
- Scores password length (up to 4 points) and character variety (up to 3 points).
- Compares passwords case-insensitively with a local common-password list.
- Gives practical feedback about missing character categories and short passwords.
- Hides password input in supported terminals using Python's `getpass` module.
- Keeps evaluation local; it does not send passwords to a server.
- Includes automated unit tests using Python's built-in `unittest` framework.

## Project structure

```text
Password-Strength-Checker/
├── password_checker.py
├── common.txt
├── tests/
│   └── test_password_checker.py
├── .gitignore
└── README.md
```

## Requirements

- Python 3.8 or newer (no third-party packages required).

## Run the program

Clone the repository:

```bash
git clone https://github.com/keertisingh6/Password-Strength-Checker.git
cd Password-Strength-Checker
```

Run the checker:

```bash
python password_checker.py
```

The password is entered through a hidden terminal prompt. Some IDE output panels may not support hidden input; use the integrated terminal if needed.

## Run automated tests

From the project root:

```bash
python -m unittest discover -s tests -v
```

## Scoring system

### Length (maximum 4 points)

| Password length | Points |
|---|---:|
| 8 characters or fewer | 0 |
| 9–12 characters | 1 |
| 13–17 characters | 2 |
| 18–20 characters | 3 |
| More than 20 characters | 4 |

### Character variety (maximum 3 points)

The checker looks for four categories: uppercase letters, lowercase letters, digits, and special characters.

| Categories present | Points |
|---|---:|
| 1 | 0 |
| 2 | 1 |
| 3 | 2 |
| 4 | 3 |

### Classification

| Score | Classification |
|---|---|
| 0–3 | Quite Weak |
| 4 | Okay |
| 5 | Pretty Good |
| 6–7 | Strong |

A password found in `common.txt` receives 0 points and is classified as Very Weak.

## Common-password list

Add one common password per line in `common.txt`. The included file is a small demonstration list, not a comprehensive dictionary or breached-password database. If the file is missing, the program continues and clearly reports that this check was skipped.

## Example output

```text
Password Strength Checker
Your password is evaluated locally and is not displayed.

--- Password Strength Report ---
Password length: 24 characters
Character categories used: 4 / 4
Strength: Strong
Score: 7 / 7

Feedback:
- Good mix of length and character types. Keep it unique and do not reuse it.
```

## Security notes and limitations

- This is an educational rule-based checker, not a guarantee that a password is secure.
- The score is a simple project rubric, not a scientific estimate of crack time or entropy.
- The local common-password file is limited and does not check live breach databases.
- A long, unique passphrase is generally preferable to a short password with predictable substitutions.
- Do not commit real passwords, personal credentials, or screenshots containing them.

## Future improvements

- Integrate a reputable password-strength estimation library such as zxcvbn.
- Add optional breached-password checking using a privacy-preserving API design.
- Add a graphical user interface and accessibility improvements.
- Expand automated tests and add continuous integration.

## License

No license has been specified. Add a license before allowing reuse of this project.
