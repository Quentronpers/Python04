#!/usr/bin/env python3

def main() -> None:
    path = "tool/ancient_fragment.txt"
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    print(f"Accessing Storage Vault: {path}")
    try:
        text = open(path)
        print("Connection established...\n")
        print("RECOVERED DATA:")
        print(text.read())
        text.close
        print("\nData recovery complete. Storage unit disconnected.")
    except Exception as e:
        print(f"Error: {e}")
        return


if __name__ == "__main__":
    main()
