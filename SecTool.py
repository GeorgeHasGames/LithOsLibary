"""LTHos multi-tool: passwords and hashes."""

import hashlib
import secrets
import string

SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?/"


def generate_password():
    length_text = input("Password length (default: 16): ").strip() or "16"
    if not length_text.isdigit() or int(length_text) < 4:
        print("Enter a length of 4 or more.")
        return
    length = int(length_text)
    symbols = input("Use symbols? (y/n, default: y): ").strip().lower() != "n"
    alphabet = string.ascii_letters + string.digits
    if symbols:
        alphabet += SYMBOLS
    password = "".join(secrets.choice(alphabet) for _ in range(length))
    print("Password:", password)


def check_strength():
    password = input("Password to check: ")
    points = 0
    if len(password) >= 8:
        points += 1
    if len(password) >= 12:
        points += 1
    if len(password) >= 16:
        points += 1
    for group, label in (
        (string.ascii_lowercase, "lower case letters"),
        (string.ascii_uppercase, "upper case letters"),
        (string.digits, "digits"),
        (SYMBOLS, "symbols"),
    ):
        if any(char in group for char in password):
            points += 1
            print("Has", label + ".")
    print("Length:", len(password))
    if points <= 2:
        print("Strength: weak")
    elif points <= 4:
        print("Strength: fair")
    elif points <= 5:
        print("Strength: good")
    else:
        print("Strength: strong")


def hash_text():
    text = input("Text to hash: ")
    data = text.encode("utf-8")
    for name in ("md5", "sha1", "sha256"):
        print(name.upper().ljust(7), hashlib.new(name, data).hexdigest())


def main():
    while True:
        print()
        print("--- Security tools ---")
        print("1. Generate a password")
        print("2. Check password strength")
        print("3. Hash text")
        print("0. Back")
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            return
        if choice == "1":
            generate_password()
        elif choice == "2":
            check_strength()
        elif choice == "3":
            hash_text()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
