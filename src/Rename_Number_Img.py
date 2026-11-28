# import os
# import sys
# import re

# # Get current directory (script location or PyInstaller executable)
# if getattr(sys, 'frozen', False):
#     current_directory = os.path.dirname(sys.executable)
# else:
#     current_directory = os.path.dirname(os.path.abspath(__file__))

# # ANSI colors
# RESET_COLOR = "\033[0m"
# BLUE = "\033[1;34m"
# GREEN = "\033[1;32m"
# RED = "\033[1;31m"
# YELLOW = "\033[1;33m"

# # Common image extensions to look for
# IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff", ".gif", ".jfif")

# # Regular expression to match names like '01.png', '102.png', etc.
# ALREADY_RENAMED_REGEX = re.compile(r"^\d+\.png$")

# def main():
#     print(f"{BLUE}=== Incremental Image Renamer ==={RESET_COLOR}\n")
#     print(f"Scanning directory: {current_directory}\n")

#     all_files = os.listdir(current_directory)
    
#     # 1. Find the highest number among images already renamed like "01.png"
#     highest_num = 0
#     for file_name in all_files:
#         if ALREADY_RENAMED_REGEX.match(file_name.lower()):
#             base_name, _ = os.path.splitext(file_name)
#             try:
#                 num = int(base_name)
#                 if num > highest_num:
#                     highest_num = num
#             except ValueError:
#                 continue

#     if highest_num > 0:
#         print(f"Detected existing sequence up to: {YELLOW}{highest_num:02d}.png{RESET_COLOR}")
#     else:
#         print("No existing numbered sequence detected. Starting fresh from 01.")

#     # 2. Gather all other images that need to be renamed
#     images_to_rename = []
#     for file_name in all_files:
#         # Check if it has a valid image extension
#         if file_name.lower().endswith(IMAGE_EXTENSIONS):
#             # Exclude it if it's already part of the target numbered sequence
#             if not ALREADY_RENAMED_REGEX.match(file_name.lower()):
#                 full_path = os.path.join(current_directory, file_name)
#                 # Store tuple: (file_name, file_modification_time)
#                 images_to_rename.append((file_name, os.path.getmtime(full_path)))

#     if not images_to_rename:
#         print(f"{YELLOW}No new images found to rename.{RESET_COLOR}")
#         input("\nPress Enter to exit...")
#         sys.exit()

#     # 3. Sort the new images by their file timestamp (oldest first)
#     images_to_rename.sort(key=lambda x: x[1])

#     print(f"Found {GREEN}{len(images_to_rename)}{RESET_COLOR} new images to process.")
#     confirm = input("Proceed with sequential renaming? (y/n): ").strip().lower()
    
#     if confirm != 'y' and confirm != 'yes':
#         print(f"{RED}Operation cancelled.{RESET_COLOR}")
#         input("\nPress Enter to exit...")
#         sys.exit()

#     print(f"\n{BLUE}Renaming files chronologically...{RESET_COLOR}")
    
#     success_count = 0
#     next_num = highest_num + 1

#     for file_name, _ in images_to_rename:
#         old_path = os.path.join(current_directory, file_name)
#         _, ext = os.path.splitext(file_name)
        
#         # Format with zero-padding (01, 02... if under 100, expands naturally to 101, 102)
#         new_file_name = f"{next_num:02d}.png"
#         new_path = os.path.join(current_directory, new_file_name)

#         print(f"  {file_name} -> {new_file_name} ... ", end="")

#         # Safety check: absolute protection against overwriting an existing file
#         if os.path.exists(new_path):
#             print(f"{RED}Skipped (File '{new_file_name}' unexpectedly exists!){RESET_COLOR}")
#             continue

#         try:
#             os.rename(old_path, new_path)
#             print(f"{GREEN}Renamed!{RESET_COLOR}")
#             success_count += 1
#             next_num += 1
#         except Exception as e:
#             print(f"{RED}Failed ({e}){RESET_COLOR}")

#     print(f"\n{YELLOW}=== Process Summary ==={RESET_COLOR}")
#     print(f"Successfully added to sequence: {GREEN}{success_count}{RESET_COLOR} files.")
#     print(f"Next image added later will become: {YELLOW}{next_num:02d}.png{RESET_COLOR}")
    
#     input("\nPress Enter to exit...")

# if __name__ == "__main__":
#     main()


import os
import sys
import re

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

# Common image extensions to look for
IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff", ".gif", ".jfif")

# FIX: Require at least 2 digits so "1.png" is treated as an unrenamed file
ALREADY_RENAMED_REGEX = re.compile(r"^\d{2,}\.png$")

def main():
    print(f"{BLUE}=== Incremental Image Renamer ==={RESET_COLOR}\n")
    print(f"Scanning directory: {current_directory}\n")

    all_files = os.listdir(current_directory)
    
    # 1. Find the highest number among images already renamed properly like "01.png"
    highest_num = 0
    for file_name in all_files:
        if ALREADY_RENAMED_REGEX.match(file_name.lower()):
            base_name, _ = os.path.splitext(file_name)
            try:
                num = int(base_name)
                if num > highest_num:
                    highest_num = num
            except ValueError:
                continue

    if highest_num > 0:
        print(f"Detected existing sequence up to: {YELLOW}{highest_num:02d}.png{RESET_COLOR}")
    else:
        print("No existing numbered sequence detected. Starting fresh from 01.")

    # 2. Gather all other images that need to be renamed (including single-digit ones like 1.png)
    images_to_rename = []
    for file_name in all_files:
        # Check if it has a valid image extension
        if file_name.lower().endswith(IMAGE_EXTENSIONS):
            # Exclude it if it's already part of the properly formatted sequence
            if not ALREADY_RENAMED_REGEX.match(file_name.lower()):
                full_path = os.path.join(current_directory, file_name)
                # Store tuple: (file_name, file_modification_time)
                images_to_rename.append((file_name, os.path.getmtime(full_path)))

    if not images_to_rename:
        print(f"{YELLOW}No new images found to rename.{RESET_COLOR}")
        input("\nPress Enter to exit...")
        sys.exit()

    # 3. Sort the new images by their file timestamp (oldest first)
    images_to_rename.sort(key=lambda x: x[1])

    print(f"Found {GREEN}{len(images_to_rename)}{RESET_COLOR} new images to process.")
    confirm = input("Proceed with sequential renaming? (y/n): ").strip().lower()
    
    if confirm != 'y' and confirm != 'yes':
        print(f"{RED}Operation cancelled.{RESET_COLOR}")
        input("\nPress Enter to exit...")
        sys.exit()

    print(f"\n{BLUE}Renaming files chronologically...{RESET_COLOR}")
    
    success_count = 0
    next_num = highest_num + 1

    for file_name, _ in images_to_rename:
        old_path = os.path.join(current_directory, file_name)
        _, ext = os.path.splitext(file_name)
        
        # Format with zero-padding (01, 02... if under 100, expands naturally to 101, 102)
        new_file_name = f"{next_num:02d}.png"
        new_path = os.path.join(current_directory, new_file_name)

        print(f"  {file_name} -> {new_file_name} ... ", end="")

        # Safety check: absolute protection against overwriting an existing file
        if os.path.exists(new_path):
            print(f"{RED}Skipped (File '{new_file_name}' unexpectedly exists!){RESET_COLOR}")
            continue

        try:
            os.rename(old_path, new_path)
            print(f"{GREEN}Renamed!{RESET_COLOR}")
            success_count += 1
            next_num += 1
        except Exception as e:
            print(f"{RED}Failed ({e}){RESET_COLOR}")

    print(f"\n{YELLOW}=== Process Summary ==={RESET_COLOR}")
    print(f"Successfully added to sequence: {GREEN}{success_count}{RESET_COLOR} files.")
    print(f"Next image added later will become: {YELLOW}{next_num:02d}.png{RESET_COLOR}")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()