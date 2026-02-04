#!/usr/bin/env python3

def main() -> None:
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===")
    print("\nInitiating secure vault access...")
    print("Vault connection established with failsafe protocols")

    print("\nSECURE EXTRACTION:")
    try:
        with open("tool/classified_data.txt", "r") as file:
            print(file.read())
    except Exception as e:
        print(f"Error : {e}")

    print("\nSECURE PRESERVATION:")
    with open("tool/security_protocols.txt", "w") as file:
        file.write("{[}CLASSIFIED{]} New security protocols archived")
        print("[CLASSIFIED] New security protocols archived")

    print("Vault automatically sealed upon completion\n")
    print("All vault operations completed with maximum security.")


if __name__ == "__main__":
    main()
