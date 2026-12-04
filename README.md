# Advanced Password Strength Checker

A local Python command-line application combining the original educational scoring rubric with **zxcvbn**, a pattern-based password guessability estimator developed from Dropbox's project.

## Advanced features

- Detects predictable patterns including dictionary words, keyboard patterns, repeated characters, sequences, dates and common substitutions.
- Adds an advanced zxcvbn score from 0–4, targeted feedback and modelled attack-time estimates.
- Retains the original 0–7 score for comparison with the internship assignment.
- Checks a small local common-password list.
- Hides terminal input with Python's `getpass`.
- Does not print, save or transmit the password.
- Rejects inputs longer than 72 characters instead of silently truncating them.
- Includes automated unit tests and GitHub Actions.

## Project structure

```text
Password-Strength-Checker/
├── .github/workflows/tests.yml
├── tests/test_password_checker.py
├── password_checker.py
├── common.txt
├── requirements.txt
├── README.md
├── SECURITY.md
└── .gitignore
```

## Setup

Python 3.8 or newer is recommended.

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python password_checker.py
```

Use a terminal that supports hidden input. The entered password is not echoed.

## Run automated tests

```bash
python -m unittest discover -s tests -v
```

## Understanding the scores

### Original educational score (0–7)

The original score awards up to four points for length and three points for character categories (uppercase, lowercase, digits and special characters). This is retained for comparison and is not a scientific security metric.

### Advanced zxcvbn score (0–4)

| Score | Label |
|---:|---|
| 0 | Very Weak |
| 1 | Weak |
| 2 | Fair |
| 3 | Strong |
| 4 | Very Strong |

zxcvbn uses pattern matching and dictionaries to estimate guessability and provides feedback and attack-time estimates. A high score does not guarantee safety.

## Attack-time estimates

The estimates are modelled scenarios, not promises about real attacker speed. Actual cracking time depends on hashing algorithms, hardware, rate limits, attacker resources and other factors. Offline fast-hash estimates assume a specific attack scenario.

## Local common-password list

`common.txt` is a small demonstration list, not a comprehensive breached-password database. If it is missing, the program reports that the local check was skipped.

## Privacy and limitations

- Evaluation is local; this application does not call a remote API.
- Passwords are not logged or persisted by the program.
- Do not use a real account password in demos, screenshots or public testing.
- This educational project is not an authentication system or a guarantee of password safety.
- zxcvbn can only use personal context that is explicitly provided; this version does not collect personal details.

## References

- [zxcvbn Python package on PyPI](https://pypi.org/project/zxcvbn/)
- [Dropbox zxcvbn project](https://github.com/dropbox/zxcvbn)
- [Python zxcvbn implementation](https://github.com/dwolfhub/zxcvbn-python)

## License

No license has been specified.
