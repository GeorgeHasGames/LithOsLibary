"""LTHos multi-tool: network checks."""

import os
import shutil
import socket
import subprocess


def ping_host():
    host = input("Host or IP to ping: ").strip()
    if not host:
        print("No host given.")
        return
    ping = shutil.which("ping")
    if ping is None:
        print("The ping program is not installed.")
        return
    command = [ping, "-n" if os.name == "nt" else "-c", "4", host]
    try:
        subprocess.run(command, check=False)
    except OSError as error:
        print("Ping failed:", error)


def dns_lookup():
    host = input("Host name to look up: ").strip()
    if not host:
        print("No host given.")
        return
    try:
        name, aliases, addresses = socket.gethostbyname_ex(host)
    except socket.gaierror as error:
        print("Lookup failed:", error)
        return
    print("Name   :", name)
    if aliases:
        print("Alias  :", ", ".join(aliases))
    for address in addresses:
        print("Address:", address)


def check_port():
    host = input("Host or IP: ").strip()
    port_text = input("Port number: ").strip()
    if not host or not port_text.isdigit():
        print("Enter a host and a port number.")
        return
    port = int(port_text)
    try:
        with socket.create_connection((host, port), timeout=3):
            print(f"Port {port} is open on {host}.")
    except OSError as error:
        print(f"Port {port} is not open: {error}")


def show_local_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.connect(("8.8.8.8", 80))
            print("Local IP:", sock.getsockname()[0])
    except OSError:
        try:
            print("Local IP:", socket.gethostbyname(socket.gethostname()))
        except OSError:
            print("Cannot find the local IP.")


def main():
    while True:
        print()
        print("--- Network tools ---")
        print("1. Ping a host")
        print("2. DNS lookup")
        print("3. Check a port")
        print("4. Show local IP")
        print("0. Back")
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            return
        if choice == "1":
            ping_host()
        elif choice == "2":
            dns_lookup()
        elif choice == "3":
            check_port()
        elif choice == "4":
            show_local_ip()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
