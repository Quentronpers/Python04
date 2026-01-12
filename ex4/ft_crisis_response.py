#!/usr/bin/env python3

def main():
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")

    filename = "tool/lost_archive.txt"
    print(f"CRISIS ALERT: Attempting access to '{filename}'...")
    
    try:
        with open(filename, "r") as file:
            content = file.read()
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
    except Exception as e:
        print(f"RESPONSE: Unexpected system anomaly: {e}")
    
    print("STATUS: Crisis handled, system stable\n")

    filename = "tool/classified_vault.txt"
    print(f"CRISIS ALERT: Attempting access to '{filename}'...")
    
    try:
        with open(filename, "r") as file:
            content = file.read()
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
    except FileNotFoundError:
        print("RESPONSE: Critical Error - Vault location unknown")
    except Exception as e:
        print(f"RESPONSE: Unexpected system anomaly: {e}")

    print("STATUS: Crisis handled, security maintained\n")

    filename = "tool/standard_archive.txt"
    print(f"ROUTINE ACCESS: Attempting access to '{filename}'...")
    
    try:
        with open(filename, "r") as file:
            content = file.read()
            print(f"SUCCESS: Archive recovered - ''{content}''")
    except Exception as e:
        print(f"RESPONSE: Operation failed: {e}")
        
    print("STATUS: Normal operations resumed\n")

    print("All crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    main()