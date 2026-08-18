import socket
import os
import sys
import datetime
import time
from colorama import Fore, Style

LOG_FILE = "security_log.txt"

def log_event(message):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.datetime.now()} - {message}\n")

def view_logs():
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            print(f.read())
    else:
        print("No logs found.")

def clear_logs():
    with open(LOG_FILE, "w") as f:
        f.write("")
    print("Logs cleared successfully.")

def scan_ports(ip, ports):
    for port in ports:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)
            result = s.connect_ex((ip, port))
            if result == 0:
                print(Fore.GREEN + f"Port {port} OPEN" + Style.RESET_ALL)
                log_event(f"Port {port} OPEN on {ip}")
            else:
                print(Fore.RED + f"Port {port} CLOSED" + Style.RESET_ALL)
            s.close()
        except Exception as e:
            log_event(f"Error scanning port {port}: {e}")

def auto_scan(ip, interval=10, cycles=5, full_scan=False):
    important_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3389]
    ports = range(20, 1025) if full_scan else important_ports

    for i in range(cycles):
        print(f"\nCycle {i+1}/{cycles}: Automated scan on {ip}...")
        scan_ports(ip, ports)
        print(f"Waiting {interval} seconds before next scan...\n")
        time.sleep(interval)

def monitor_logs():
    print("\nChecking logs...")
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            logs = f.readlines()
            for line in logs[-10:]:  # check last 10 entries
                if "Error" in line:
                    print(Fore.YELLOW + f"Suspicious log entry: {line.strip()}" + Style.RESET_ALL)
                if "OPEN" in line and any(p in line for p in ["21","23","3389"]):
                    print(Fore.RED + f"Critical port open detected: {line.strip()}" + Style.RESET_ALL)
    else:
        print("No logs found.")

def main():
    while True:
        print("\nCybersecurity Toolkit")
        print("1. Scan Ports (Choose Important or Full)")
        print("2. View Logs")
        print("3. Auto Scan (every 10s, 5 cycles)")
        print("4. Clear Logs")
        print("5. Monitor Logs")
        print("6. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            ip = input("Enter IP address: ")
            print("\nChoose scan type:")
            print("1. Important Ports (Quick Scan)")
            print("2. Full Range (20–1024)")
            scan_type = input("Enter choice: ")

            if scan_type == "1":
                ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3389]
            elif scan_type == "2":
                ports = range(20, 1025)
            else:
                print("Invalid choice. Defaulting to important ports.")
                ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3389]

            scan_ports(ip, ports)

        elif choice == "2":
            view_logs()

        elif choice == "3":
            ip = input("Enter IP address: ")
            print("\nChoose scan type for automation:")
            print("1. Important Ports")
            print("2. Full Range (20–1024)")
            scan_type = input("Enter choice: ")
            full_scan = True if scan_type == "2" else False
            auto_scan(ip, interval=10, cycles=5, full_scan=full_scan)

        elif choice == "4":
            clear_logs()

        elif choice == "5":
            monitor_logs()

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
