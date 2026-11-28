import os
import sys

# Get the current directory (where the script is located or the executable is running from)
if getattr(sys, 'frozen', False):  # If running as a PyInstaller executable
    current_directory = os.path.dirname(sys.executable)
else:  # If running as a Python script
    current_directory = os.path.dirname(os.path.abspath(__file__))

# ANSI escape codes for colors
RESET_COLOR = "\033[0m"
GREEN = "\033[1;32m"
RED = "\033[1;31m"
YELLOW = "\033[1;33m"

# Loop through all files in the current directory and subdirectories
deleted_files = 0
for dirpath, _, filenames in os.walk(current_directory):
    for file_name in filenames:
        if file_name.startswith("._"):
            file_path = os.path.join(dirpath, file_name)
            try:
                os.remove(file_path)
                print(f"{GREEN}Deleted: {file_path}{RESET_COLOR}")
                deleted_files += 1
            except Exception as e:
                print(f"{RED}Error deleting {file_path}: {e}{RESET_COLOR}")

# Summary
if deleted_files > 0:
    print(f"{YELLOW}\nTotal files deleted: {deleted_files}{RESET_COLOR}")
else:
    print(f"{YELLOW}\nNo '._' files found in the directory or subdirectories.{RESET_COLOR}")
