import subprocess
import os
import re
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

# Common video extensions to look for
VIDEO_EXTENSIONS = (".mp4", ".mkv", ".avi", ".mov", ".flv", ".wmv")

def get_video_files():
    """Lists and alphabetically sorts all video files in the current directory."""
    files = [f for f in os.listdir(current_directory) if f.lower().endswith(VIDEO_EXTENSIONS)]
    # Case-insensitive alphabetical sort
    files.sort(key=str.lower)
    return files

def main():
    print(f"{BLUE}=== Video Merger Tool ==={RESET_COLOR}\n")
    
    video_files = get_video_files()
    
    if not video_files:
        print(f"{RED}No video files found in the directory:{RESET_COLOR} {current_directory}")
        input("\nPress Enter to exit...")
        sys.exit()

    if len(video_files) < 2:
        print(f"{YELLOW}Found only 1 video file: {video_files[0]}{RESET_COLOR}")
        print(f"{RED}You need at least 2 videos to merge.{RESET_COLOR}")
        input("\nPress Enter to exit...")
        sys.exit()

    # Display the chronological merge list to the user
    print(f"{YELLOW}The following videos will be merged in this exact order:{RESET_COLOR}")
    for idx, file_name in enumerate(video_files, 1):
        print(f"  [{idx}] {file_name}")
        
    # Get the extension of the first video to determine output format uniformity
    _, primary_ext = os.path.splitext(video_files[0])
    output_file_name = f"merged_output{primary_ext}"
    output_path = os.path.join(current_directory, output_file_name)

    # Prompt user validation before proceeding
    confirm = input(f"\nProceed with merging these {len(video_files)} files into '{output_file_name}'? (y/n): ").strip().lower()
    if confirm != 'y' and confirm != 'yes':
        print(f"{RED}Merge cancelled by user.{RESET_COLOR}")
        input("\nPress Enter to exit...")
        sys.exit()

    # Create the temporary text list required for ffmpeg concat demuxer
    # Paths must handle specialized characters correctly
    concat_list_path = os.path.join(current_directory, "ffmpeg_merge_list.txt")
    try:
        with open(concat_list_path, "w", encoding="utf-8") as f:
            for file_name in video_files:
                # Escape single quotes for ffmpeg format requirements
                safe_name = file_name.replace("'", "'\\''")
                f.write(f"file '{safe_name}'\n")
    except Exception as e:
        print(f"{RED}Failed to create temporary merge instruction file: {e}{RESET_COLOR}")
        input("\nPress Enter to exit...")
        sys.exit()

    # FFmpeg command using stream-copy (no re-encoding, extremely fast)
    command = [
        "ffmpeg",
        "-f", "concat",
        "-safe", "0",
        "-i", concat_list_path,
        "-c", "copy",
        "-y",
        output_path
    ]

    print(f"\n{BLUE}Processing merge via stream copy...{RESET_COLOR}")

    process = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )

    time_regex = re.compile(r"time=(\d+:\d+:\d+\.\d+)")

    # Track progress output
    for line in process.stdout:
        match = time_regex.search(line)
        if match:
            elapsed_time = match.group(1)
            print(f"{GREEN}Merging in progress... (Current timestamp location: {elapsed_time}){RESET_COLOR}", end="\r")

    process.wait()

    # Clean up the temporary list file
    if os.path.exists(concat_list_path):
        os.remove(concat_list_path)

    if process.returncode == 0:
        print(f"\n{YELLOW}Success! Saved merged file as: {output_file_name}{RESET_COLOR}")
    else:
        print(f"\n{RED}Error: FFmpeg failed to merge the files.{RESET_COLOR}")
        print(f"{RED}Ensure all videos share identical resolutions, framerates, and codecs.{RESET_COLOR}")

    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()