import os
import sys
from PIL import Image

# ANSI colors
RESET = "\033[0m"
GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
RED = "\033[1;31m"

# Get current directory (script location or PyInstaller executable)
if getattr(sys, 'frozen', False):
    current_directory = os.path.dirname(sys.executable)
else:
    current_directory = os.path.dirname(os.path.abspath(__file__))

# Supported image extensions
supported_formats = ('.jpg', '.jpeg', '.png')

# Loop through all image files
for file_name in os.listdir(current_directory):
    if file_name.lower().endswith(supported_formats):
        input_path = os.path.join(current_directory, file_name)
        base_name, ext = os.path.splitext(file_name)
        ext = ext.lower()
        output_path = os.path.join(current_directory, f"{base_name}_compressed{ext}")

        try:
            with Image.open(input_path) as img:
                # Ensure RGB mode for JPEG
                if ext in [".jpg", ".jpeg"]:
                    img = img.convert("RGB")
                    img.save(
                        output_path,
                        "JPEG",
                        quality=70,         # High quality
                        optimize=True,      # Efficient compression
                        progressive=True    # Faster loading
                    )
                elif ext == ".png":
                    img.save(
                        output_path,
                        "PNG",
                        optimize=True,      # Efficient compression
                        compress_level=9    # Balanced compression level (0–9)
                    )

            print(f"{YELLOW}Compressed: {file_name} → {base_name}_compressed{ext}{RESET}")
        except Exception as e:
            print(f"{RED}Failed to compress {file_name}: {e}{RESET}")
