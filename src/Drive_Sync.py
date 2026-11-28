import os
import shutil
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

SOURCE_DIR = r"G:\My Drive"
DEST_DIR = r"D:\."

def sync_folders(src, dst):
    for root, dirs, files in os.walk(src):
        relative_path = os.path.relpath(root, src)
        dest_root = os.path.join(dst, relative_path)

        # Create missing directories silently
        if not os.path.exists(dest_root):
            os.makedirs(dest_root)

        for file in files:
            src_file = os.path.join(root, file)
            dst_file = os.path.join(dest_root, file)

            if not os.path.exists(dst_file):
                shutil.copy2(src_file, dst_file)

                print(
                    Fore.GREEN + "[COPIED] " +
                    Fore.CYAN + src_file +
                    Fore.WHITE + "    →    " +
                    Fore.YELLOW + dst_file
                )

if __name__ == "__main__":
    print(Fore.MAGENTA + "Starting sync G → D...\n")
    sync_folders(SOURCE_DIR, DEST_DIR)
    print(Style.BRIGHT + Fore.MAGENTA + "\nSync completed.")
