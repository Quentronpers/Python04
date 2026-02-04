#!/usr/bin/env python3

import sys


def main() -> None:
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")

    arch_id = input("Input Stream active. Enter archivist ID: ")
    print("Input Stream active. Enter status report: ")
    stat_report = sys.stdin.readline()
    stat_report = stat_report.strip()

    sys.stdout.write(f"\n{{[}}STANDARD{{]}} Archive status from {arch_id}:"
                     f"{stat_report}\n")
    sys.stderr.write("{[}ALERT{]} System diagnostic: Communication"
                     "channels verified\n")
    sys.stdout.write("{[}STANDARD{]} Data transmission complete\n")

    print("\nThree-channel communication test successful.")


if __name__ == "__main__":
    main()
