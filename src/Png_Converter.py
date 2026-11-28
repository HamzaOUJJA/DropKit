import os
import sys
from PIL import Image

# Enable HEIC support for Pillow
try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    pass  # If pillow-heif isn't installed, HEIC files will just fail gracefully during conversion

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
TARGET_EXTENSIONS = (".png", ".jpg", ".heic", ".jpeg", ".webp", ".bmp", ".tiff", ".tif", ".gif", ".jfif")

def main():
    print(f"{BLUE}=== Quick File Image Converter to PNG ==={RESET_COLOR}\n")
    print(f"Scanning directory: {current_directory}\n")

    # Find all files matching the targeted extensions
    files_to_convert = [
        f for f in os.listdir(current_directory) 
        if f.lower().endswith(TARGET_EXTENSIONS)
    ]

    if not files_to_convert:
        print(f"{YELLOW}No matching image files found to convert.{RESET_COLOR}")
        input("\nPress Enter to exit...")
        sys.exit()

    print(f"Found {GREEN}{len(files_to_convert)}{RESET_COLOR} files to convert to true .png.")
    confirm = input("Are you sure you want to convert these files? (y/n): ").strip().lower()
    
    if confirm != 'y' and confirm != 'yes':
        print(f"{RED}Operation cancelled.{RESET_COLOR}")
        input("\nPress Enter to exit...")
        sys.exit()

    # Ask user if they want to delete the original files after successful conversion
    delete_orig = input("Delete original files after successful conversion? (y/n): ").strip().lower()
    delete_originals = (delete_orig == 'y' or delete_orig == 'yes')

    print(f"\n{BLUE}Converting files...{RESET_COLOR}")
    
    success_count = 0
    fail_count = 0

    for idx, file_name in enumerate(files_to_convert, 1):
        old_path = os.path.join(current_directory, file_name)
        base_name, _ = os.path.splitext(file_name)
        new_file_name = f"{base_name}.png"
        new_path = os.path.join(current_directory, new_file_name)

        print(f"  [{idx}/{len(files_to_convert)}] {file_name} -> {new_file_name} ... ", end="")

        # Check if the destination filename already exists to prevent overwriting files
        if os.path.exists(new_path):
            print(f"{RED}Skipped (A file named '{new_file_name}' already exists){RESET_COLOR}")
            fail_count += 1
            continue

        try:
            # Open the image, convert color space to RGB if necessary (e.g. for CMYK JPEGs), and save as PNG
            with Image.open(old_path) as img:
                # If image has an alpha channel (transparency) keep it, otherwise convert to RGB
                if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
                    img.save(new_path, 'PNG')
                else:
                    img.convert('RGB').save(new_path, 'PNG')
            
            print(f"{GREEN}Converted!{RESET_COLOR}", end="")
            success_count += 1

            # Delete the original file if requested
            if delete_originals:
                os.remove(old_path)
                print(f" {YELLOW}(Original deleted){RESET_COLOR}")
            else:
                print("") # Print newline

        except Exception as e:
            print(f"{RED}Failed ({e}){RESET_COLOR}")
            fail_count += 1

    print(f"\n{YELLOW}=== Process Summary ==={RESET_COLOR}")
    print(f"Successfully converted: {GREEN}{success_count}{RESET_COLOR}")
    if fail_count > 0:
        print(f"Skipped / Failed: {RED}{fail_count}{RESET_COLOR}")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()