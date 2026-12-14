"""LTHos multi-tool: file helpers."""

import hashlib
import os

CHUNK = 1024 * 1024
SKIP_FOLDERS = (".git", "__pycache__", ".venv", "node_modules")


def human_bytes(size):
    """Turn a byte count into a short readable text."""
    size = float(size)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024 or unit == "TB":
            if unit == "B":
                return f"{int(size)} B"
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def hash_file():
    path = input("File to hash: ").strip().strip('"')
    if not os.path.isfile(path):
        print("File not found:", path)
        return
    digest = hashlib.sha256()
    try:
        with open(path, "rb") as handle:
            for chunk in iter(lambda: handle.read(CHUNK), b""):
                digest.update(chunk)
    except OSError as error:
        print("Cannot read the file:", error)
        return
    print("SHA-256:", digest.hexdigest())


def largest_files():
    folder = input("Folder to search (default: current folder): ").strip().strip('"') or "."
    count_text = input("How many files to show (default: 10): ").strip() or "10"
    if not count_text.isdigit():
        print("Enter a number.")
        return
    if not os.path.isdir(folder):
        print("Folder not found:", folder)
        return
    files = []
    for root, dirs, names in os.walk(folder):
        dirs[:] = [name for name in dirs if name not in SKIP_FOLDERS]
        for name in names:
            path = os.path.join(root, name)
            try:
                files.append((os.path.getsize(path), path))
            except OSError:
                pass
    if not files:
        print("No files found.")
        return
    files.sort(reverse=True)
    for size, path in files[: int(count_text)]:
        print(f"{human_bytes(size):>10}  {path}")


def search_text():
    folder = input("Folder to search (default: current folder): ").strip().strip('"') or "."
    needle = input("Text to find: ")
    if not needle:
        print("No text given.")
        return
    if not os.path.isdir(folder):
        print("Folder not found:", folder)
        return
    found = 0
    for root, dirs, names in os.walk(folder):
        dirs[:] = [name for name in dirs if name not in SKIP_FOLDERS]
        for name in names:
            path = os.path.join(root, name)
            try:
                with open(path, "r", encoding="utf-8", errors="ignore") as handle:
                    for number, line in enumerate(handle, start=1):
                        if needle.lower() in line.lower():
                            print(f"{path}:{number}: {line.strip()}")
                            found += 1
            except OSError:
                pass
    if found == 0:
        print("No match found.")
    else:
        print(f"{found} match(es) found.")


def count_file():
    path = input("File to count: ").strip().strip('"')
    if not os.path.isfile(path):
        print("File not found:", path)
        return
    lines = 0
    words = 0
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as handle:
            for line in handle:
                lines += 1
                words += len(line.split())
    except OSError as error:
        print("Cannot read the file:", error)
        return
    print("Lines:", lines)
    print("Words:", words)


def main():
    while True:
        print()
        print("--- File tools ---")
        print("1. Hash a file (SHA-256)")
        print("2. Find the largest files")
        print("3. Search text in files")
        print("4. Count lines and words")
        print("0. Back")
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            return
        if choice == "1":
            hash_file()
        elif choice == "2":
            largest_files()
        elif choice == "3":
            search_text()
        elif choice == "4":
            count_file()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
