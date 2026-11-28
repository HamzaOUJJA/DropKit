import os
import sys
import shutil

# ANSI colors
RESET_COLOR = "\033[0m"
BLUE = "\033[1;34m"
GREEN = "\033[1;32m"
RED = "\033[1;31m"
YELLOW = "\033[1;33m"

# Define Paths
SOURCE_DIR = r"G:\My Drive\♫"
EXCLUDE_DIR = r"G:\My Drive\♫\Shorts"
DEST_DIR = r"G:\My Drive\♫-All"

def main():
    print(f"{BLUE}=== Flatten Folder & Copy Script ==={RESET_COLOR}\n")
    print(f"Scanning source directory: {SOURCE_DIR}")
    print(f"Excluding directory:       {EXCLUDE_DIR}")
    print(f"Destination directory:    {DEST_DIR}\n")

    # Ensure source directory exists
    if not os.path.exists(SOURCE_DIR):
        print(f"{RED}Error: Source directory '{SOURCE_DIR}' does not exist.{RESET_COLOR}")
        input("\nPress Enter to exit...")
        sys.exit()

    # Collect all files to copy, skipping the excluded directory
    files_to_copy = []
    
    for root, dirs, files in os.walk(SOURCE_DIR):
        # Check if the current folder path starts with the excluded path
        # os.path.abspath ensures the path strings format match perfectly
        if os.path.abspath(root).startswith(os.path.abspath(EXCLUDE_DIR)):
            continue
            
        # Also prevent scanning into the destination folder if it happens to be inside source
        if os.path.abspath(root).startswith(os.path.abspath(DEST_DIR)):
            continue

        for file in files:
            full_path = os.path.join(root, file)
            files_to_copy.append((full_path, file))

    if not files_to_copy:
        print(f"{YELLOW}No files found to copy.{RESET_COLOR}")
        input("\nPress Enter to exit...")
        sys.exit()

    print(f"Found {GREEN}{len(files_to_copy)}{RESET_COLOR} files to copy to the destination folder.")
    confirm = input("Are you sure you want to proceed? (y/n): ").strip().lower()
    
    if confirm not in ('y', 'yes'):
        print(f"{RED}Operation cancelled.{RESET_COLOR}")
        input("\nPress Enter to exit...")
        sys.exit()

    # Create destination folder if it doesn't exist
    if not os.path.exists(DEST_DIR):
        os.makedirs(DEST_DIR)

    print(f"\n{BLUE}Copying files...{RESET_COLOR}")
    
    success_count = 0
    fail_count = 0

    for idx, (src_path, file_name) in enumerate(files_to_copy, 1):
        base_name, extension = os.path.splitext(file_name)
        dest_path = os.path.join(DEST_DIR, file_name)
        
        # Handle duplicate filenames in the flat destination folder
        counter = 1
        while os.path.exists(dest_path):
            new_file_name = f"{base_name}_{counter}{extension}"
            dest_path = os.path.join(DEST_DIR, new_file_name)
            counter += 1

        final_file_name = os.path.basename(dest_path)
        print(f"  [{idx}/{len(files_to_copy)}] Copying: {file_name} -> {final_file_name} ... ", end="")

        try:
            shutil.copy2(src_path, dest_path) # copy2 preserves metadata like creation dates
            print(f"{GREEN}Copied!{RESET_COLOR}")
            success_count += 1
        except Exception as e:
            print(f"{RED}Failed ({e}){RESET_COLOR}")
            fail_count += 1

    print(f"\n{YELLOW}=== Process Summary ==={RESET_COLOR}")
    print(f"Successfully copied: {GREEN}{success_count}{RESET_COLOR}")
    if fail_count > 0:
        print(f"Failed:              {RED}{fail_count}{RESET_COLOR}")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()