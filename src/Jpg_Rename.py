import os
import sys

# Get current directory (script location or PyInstaller executable)
if getattr(sys, 'frozen', False):
    current_directory = os.path.dirname(sys.executable)
else:
    current_directory = os.path.dirname(os.path.abspath(__file__))

# ANSI colors
RESET_COLOR = "\033[0m"
BLUE = "\033[1;34m"
GREEN = "\033[1;32m"
RED = "\033[1;31m"
YELLOW = "\033[1;33m"

# Target extensions to scan for (excluding .png itself)
TARGET_EXTENSIONS = (".png", ".heic", ".jpeg", ".webp", ".bmp", ".tiff", ".tif", ".gif", ".jfif")

def main():
    print(f"{BLUE}=== Quick File Extension Renamer ==={RESET_COLOR}\n")
    print(f"Scanning directory: {current_directory}\n")

    # Find all files matching the targeted extensions
    files_to_rename = [
        f for f in os.listdir(current_directory) 
        if f.lower().endswith(TARGET_EXTENSIONS)
    ]

    if not files_to_rename:
        print(f"{YELLOW}No matching files found to rename.{RESET_COLOR}")
        input("\nPress Enter to exit...")
        sys.exit()

    print(f"Found {GREEN}{len(files_to_rename)}{RESET_COLOR} files to change to .png.")
    confirm = input("Are you sure you want to change their extensions? (y/n): ").strip().lower()
    
    if confirm != 'y' and confirm != 'yes':
        print(f"{RED}Operation cancelled.{RESET_COLOR}")
        input("\nPress Enter to exit...")
        sys.exit()

    print(f"\n{BLUE}Renaming files...{RESET_COLOR}")
    
    success_count = 0
    fail_count = 0

    for idx, file_name in enumerate(files_to_rename, 1):
        old_path = os.path.join(current_directory, file_name)
        base_name, _ = os.path.splitext(file_name)
        new_file_name = f"{base_name}.jpg"
        new_path = os.path.join(current_directory, new_file_name)

        print(f"  [{idx}/{len(files_to_rename)}] {file_name} -> {new_file_name} ... ", end="")

        # Check if the destination filename already exists to prevent overwriting files
        if os.path.exists(new_path):
            print(f"{RED}Skipped (A file named '{new_file_name}' already exists){RESET_COLOR}")
            fail_count += 1
            continue

        try:
            # Performs the literal file rename operation
            os.rename(old_path, new_path)
            print(f"{GREEN}Renamed!{RESET_COLOR}")
            success_count += 1
        except Exception as e:
            print(f"{RED}Failed ({e}){RESET_COLOR}")
            fail_count += 1

    print(f"\n{YELLOW}=== Process Summary ==={RESET_COLOR}")
    print(f"Successfully renamed: {GREEN}{success_count}{RESET_COLOR}")
    if fail_count > 0:
        print(f"Skipped / Failed: {RED}{fail_count}{RESET_COLOR}")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()