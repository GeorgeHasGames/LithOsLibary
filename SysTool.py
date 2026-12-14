"""LTHos multi-tool: system information."""

import os
import platform
import shutil
import socket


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


def uptime_text():
    """Show how long this machine has run. Linux only."""
    try:
        with open("/proc/uptime", "r", encoding="ascii") as uptime_file:
            seconds = int(float(uptime_file.read().split()[0]))
    except (OSError, ValueError, IndexError):
        return "not available on this system"
    days, rest = divmod(seconds, 86400)
    hours, rest = divmod(rest, 3600)
    minutes = rest // 60
    if days:
        return f"{days} d {hours} h {minutes} min"
    return f"{hours} h {minutes} min"


def memory_text():
    """Show used and total memory. Linux only."""
    try:
        values = {}
        with open("/proc/meminfo", "r", encoding="ascii") as meminfo:
            for line in meminfo:
                key, rest = line.split(":", 1)
                values[key] = int(rest.strip().split()[0])
    except (OSError, ValueError):
        return "not available on this system"
    total = values.get("MemTotal", 0)
    free = values.get("MemAvailable", values.get("MemFree", 0))
    if not total:
        return "not available on this system"
    used = total - free
    percent = used / total * 100
    return (f"{human_bytes(used * 1024)} used of {human_bytes(total * 1024)}"
            f" ({percent:.0f}%)")


def show_summary():
    print("System   :", platform.system(), platform.release())
    print("Machine  :", platform.machine())
    print("Host     :", socket.gethostname())
    print("User     :", os.environ.get("USER") or os.environ.get("USERNAME") or "?")
    print("Python   :", platform.python_version())
    print("CPU cores:", os.cpu_count())
    print("Uptime   :", uptime_text())


def show_disk():
    path = input("Folder to check (default: current folder): ").strip() or "."
    try:
        total, used, free = shutil.disk_usage(path)
    except OSError as error:
        print("Cannot read that folder:", error)
        return
    print("Total:", human_bytes(total))
    print("Used :", human_bytes(used))
    print("Free :", human_bytes(free))


def show_memory():
    print("Memory:", memory_text())


def main():
    while True:
        print()
        print("--- System tools ---")
        print("1. System summary")
        print("2. Disk usage")
        print("3. Memory usage")
        print("0. Back")
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            return
        if choice == "1":
            show_summary()
        elif choice == "2":
            show_disk()
        elif choice == "3":
            show_memory()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
