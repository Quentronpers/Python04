#!/usr/bin/env python3

def main():
    filename = "tool/new_discovery.txt"
    
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    print(f"Initializing new storage unit: {filename}")
    
    try:
        file = open(filename, "w")
        print("Storage unit created successfully...\n")
        
        print("Inscribing preservation data...")
        
        entry1 = "{[}ENTRY 001{]} New quantum algorithm discovered"
        entry2 = "{[}ENTRY 002{]} Efficiency increased by 347%"
        entry3 = "{[}ENTRY 003{]} Archived by Data Archivist trainee"
        
        file.write(entry1 + "\n")
        print(entry1)
        
        file.write(entry2 + "\n")
        print(entry2)
        
        file.write(entry3 + "\n")
        print(entry3)
        
        file.close()
        
    except Exception as e:
        print(f"Error: {e}")
        return

    print("\nData inscription complete. Storage unit sealed.")
    print(f"Archive '{filename}' ready for long-term preservation.")


if __name__ == "__main__":
    main()
