"""LTHos multi-tool: text and encoding helpers."""

import base64
import codecs


def encode_base64():
    text = input("Text to encode: ")
    print("Encoded:", base64.b64encode(text.encode("utf-8")).decode("ascii"))


def decode_base64():
    text = input("Base64 text to decode: ").strip()
    try:
        data = base64.b64decode(text, validate=True).decode("utf-8", errors="replace")
    except ValueError:
        print("That is not valid Base64.")
        return
    print("Decoded:", data)


def count_text():
    text = input("Text to count: ")
    print("Characters:", len(text))
    print("Words     :", len(text.split()))


def change_case():
    text = input("Text to change: ")
    choice = input("1. Upper  2. Lower  3. Title: ").strip()
    if choice == "1":
        print(text.upper())
    elif choice == "2":
        print(text.lower())
    elif choice == "3":
        print(text.title())
    else:
        print("Invalid choice.")


def rotate13():
    text = input("Text to rotate: ")
    print(codecs.encode(text, "rot13"))


def main():
    while True:
        print()
        print("--- Text tools ---")
        print("1. Encode Base64")
        print("2. Decode Base64")
        print("3. Count characters and words")
        print("4. Change case")
        print("5. ROT13")
        print("0. Back")
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            return
        if choice == "1":
            encode_base64()
        elif choice == "2":
            decode_base64()
        elif choice == "3":
            count_text()
        elif choice == "4":
            change_case()
        elif choice == "5":
            rotate13()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
