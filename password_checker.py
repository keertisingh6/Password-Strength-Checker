import string


def check_password_strength(password):
    """Evaluate password length, character diversity, and common-password usage."""

    uppercase = any(c in string.ascii_uppercase for c in password)
    lowercase = any(c in string.ascii_lowercase for c in password)
    special = any(c in string.punctuation for c in password)
    digits = any(c in string.digits for c in password)

    length = len(password)
    score = 0
    characters = [uppercase, lowercase, special, digits]

    # Award points for password length.
    if length > 8:
        score += 1
    if length > 12:
        score += 1
    if length > 17:
        score += 1
    if length > 20:
        score += 1

    # Reject passwords found in the supplied common-password list.
    try:
        with open("common.txt", "r", encoding="utf-8") as file:
            common_passwords = {line.strip() for line in file}
    except FileNotFoundError:
        common_passwords = set()
        print("Warning: common.txt was not found. Common-password checking was skipped.")

    if password.casefold() in {item.casefold() for item in common_passwords}:
        print("Password was found in a common list.")
        print("Score: 0 out of 7")
        return

    print(f"Password length is {length}, adding {score} points")

    # Award up to 3 points for using different character types.
    character_types = sum(characters)
    if character_types > 1:
        score += 1
    if character_types > 2:
        score += 1
    if character_types > 3:
        score += 1

    print(f"Password has {character_types} different character types")

    if score < 4:
        strength = "Quite Weak"
    elif score == 4:
        strength = "Okay"
    elif score < 6:
        strength = "Pretty Good"
    else:
        strength = "Strong"

    print(f"Password strength: {strength} ({score} out of 7)")


if __name__ == "__main__":
    password = input("Enter your password: ")
    check_password_strength(password)
