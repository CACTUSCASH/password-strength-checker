"""
Password Strength Checker
------------------------
This module provides a simple command‑line utility to evaluate the strength of a user‑supplied password. It checks a few basic heuristics commonly used when assessing password strength:

* Length: Passwords should be at least 8 characters long.
* Lowercase letters: Passwords should include lowercase characters.
* Uppercase letters: Passwords should include uppercase characters.
* Digits: Passwords should include numbers.
* Special characters: Passwords should include punctuation or other non‑alphanumeric symbols.

Each satisfied criterion increases the strength rating. The final strength is categorized as:

- **Weak** (fewer than 3 criteria met)
- **Medium** (exactly 3 criteria met)
- **Strong** (4 or 5 criteria met)

This tool is intended for educational purposes; it does not represent a comprehensive password audit and should not be relied upon for professional security assessments.
"""

import string
import sys
from getpass import getpass


def check_password_strength(password: str) -> str:
    """Return a textual strength rating for the given password.

    Args:
        password: The password string to evaluate.

    Returns:
        A string rating of "Weak", "Medium", or "Strong".
    """
    if not password:
        return "Weak"

    criteria_met = 0
    # Criterion 1: length at least 8
    if len(password) >= 8:
        criteria_met += 1
    # Criterion 2: contains lowercase
    if any(c.islower() for c in password):
        criteria_met += 1
    # Criterion 3: contains uppercase
    if any(c.isupper() for c in password):
        criteria_met += 1
    # Criterion 4: contains digit
    if any(c.isdigit() for c in password):
        criteria_met += 1
    # Criterion 5: contains special character
    if any(c in string.punctuation for c in password):
        criteria_met += 1

    if criteria_met >= 4:
        return "Strong"
    elif criteria_met == 3:
        return "Medium"
    else:
        return "Weak"


def main() -> None:
    """Prompt the user for a password and print its strength rating."""
    try:
        password = getpass("Enter a password to evaluate: ")
    except Exception:
        # Fallback to input() if getpass fails (e.g., in certain environments)
        password = input("Enter a password to evaluate: ")

    rating = check_password_strength(password)
    print(f"Password strength: {rating}")


if __name__ == "__main__":
    main()
