# Password Strength Checker

A beginner-friendly Python command-line program that evaluates a password using its length, character diversity, and whether it appears in a local list of commonly used passwords.

## Features

- Checks for uppercase letters, lowercase letters, digits, and special characters.
- Awards up to 4 points based on password length.
- Awards up to 3 points based on the number of character categories present.
- Checks the entered password against a local `common.txt` list.
- Displays a strength classification and a score out of 7.

## Requirements

- Python 3
- No third-party packages are required.

## Project files

```text
Password-Strength-Checker/
├── password_checker.py
├── common.txt
└── README.md
```

## How to run

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python password_checker.py
   ```

4. Enter a password when prompted.

## Common password list

The program reads `common.txt` from the current working directory. Put one commonly used password on each line. A small sample list is included in this repository; it is for demonstration only and is not a comprehensive breach or dictionary corpus.

If `common.txt` is missing, the program warns that the common-password check is skipped and continues with the other checks.

## Scoring

### Password length

| Length | Points |
|---|---:|
| 8 characters or fewer | 0 |
| 9–12 characters | 1 |
| 13–17 characters | 2 |
| 18–20 characters | 3 |
| More than 20 characters | 4 |

### Character diversity

| Character categories present | Points |
|---|---:|
| 1 category | 0 |
| 2 categories | 1 |
| 3 categories | 2 |
| 4 categories | 3 |

Categories: uppercase letters, lowercase letters, digits, and special characters.

### Strength classification

| Score | Classification |
|---|---|
| 0–3 | Quite Weak |
| 4 | Okay |
| 5 | Pretty Good |
| 6–7 | Strong |

A password found in `common.txt` is immediately assigned a score of 0.

## Example

```text
Enter your password: password123
Password was found in a common list.
Score: 0 out of 7
```

## Limitations

This is an educational password checker based on simple rules. It does not measure real-world resistance to modern password cracking, check breached-password services, or replace a dedicated password-strength estimator. Do not enter a real personal password into a demonstration tool or publish passwords in screenshots.

## License

No license has been specified.
