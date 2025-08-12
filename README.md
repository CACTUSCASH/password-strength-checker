# Password Strength Checker

A simple command‑line tool for evaluating password strength based on common heuristics.  It checks password length and the presence of lowercase letters, uppercase letters, numbers and special characters, then categorizes the result as **Weak**, **Medium** or **Strong**.

## Features

- **Length check:** Ensures your password is at least 8 characters long.
- **Character variety:** Detects lowercase and uppercase letters, digits and special characters.
- **Human‑readable output:** Returns a clear rating (Weak/Medium/Strong) based on the number of criteria met.
- **Secure input:** Uses `getpass` to read the password without echoing it to the terminal when supported.

## Usage

1. Clone or download this repository.
2. Run the script from the command line:

```bash
python3 password_strength_checker.py
```

You will be prompted to enter a password.  The tool will evaluate it and display a strength rating.  Here’s an example:

```bash
$ python3 password_strength_checker.py
Enter a password to evaluate:  
Password strength: Medium
```

## Disclaimer

This tool is intended for educational purposes and basic demonstrations only.  It checks only a handful of common password criteria and should **not** be considered a comprehensive password auditor.  Always follow best practices and use trusted security guidelines when creating and managing passwords.
a comprehensive password auditor.  Always follow best practices and use trusted security guidelines when creating and managing passwords.
