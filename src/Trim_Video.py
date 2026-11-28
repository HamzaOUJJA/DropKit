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
    """Lists all video files in the current directory."""
    files = [f for f in os.listdir(current_directory) if f.lower().endswith(VIDEO_EXTENSIONS)]
    return files

def main():
    print(f"{BLUE}=== Video Trimmer Tool ==={RESET_COLOR}\n")
    
    video_files = get_video_files()
    
    if not video_files:
        print(f"{RED}No video files found in the directory:{RESET_COLOR} {current_directory}")
        input("\nPress Enter to exit...")
        sys.exit()

    # If multiple files exist, let the user select one
    print(f"{YELLOW}Available videos:{RESET_COLOR}")
    for idx, file_name in enumerate(video_files, 1):
        print(f"  [{idx}] {file_name}")
        
    while True:
        try:
            choice = int(input(f"\nSelect a video number (1-{len(video_files)}): "))
            if 1 <= choice <= len(video_files):
                selected_file = video_files[choice - 1]
                break
            print(f"{RED}Invalid selection. Choose a number from the list.{RESET_COLOR}")
        except ValueError:
            print(f"{RED}Please enter a valid number.{RESET_COLOR}")

    input_path = os.path.join(current_directory, selected_file)
    base_name, ext = os.path.splitext(selected_file)
    output_file_name = f"{base_name}_trimmed{ext}"
    output_path = os.path.join(current_directory, output_file_name)

    print(f"\nSelected: {GREEN}{selected_file}{RESET_COLOR}")
    print(f"Format examples for input: {YELLOW}00:01:30{RESET_COLOR} (1 min 30s) or just {YELLOW}90{RESET_COLOR} (90 seconds)")
    
    start_time = input("Enter START time: ").strip()
    finish_time = input("Enter FINISH time: ").strip()

    # Get total duration of clip for progress calculation if using timestamps, 
    # though stream-copying (-c copy) is usually so instant it might bypass progress visibility.
    ffprobe_cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        input_path
    ]
    try:
        result = subprocess.run(ffprobe_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        total_duration = float(result.stdout.strip())
    except Exception:
        total_duration = 0

    # ffmpeg command using '-to' for exact finish point. 
    # Uses '-c copy' for instant trimming without quality loss.
    command = [
        "ffmpeg",
        "-ss", start_time,
        "-to", finish_time,
        "-i", input_path,
        "-c", "copy",
        "-y",
        output_path
    ]

    print(f"\n{BLUE}Processing trim...{RESET_COLOR}")

    process = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )

    time_regex = re.compile(r"time=(\d+:\d+:\d+\.\d+)")

    def calculate_seconds(time_string):
        try:
            time_parts = list(map(float, time_string.split(":")))
            return time_parts[0] * 3600 + time_parts[1] * 60 + time_parts[2]
        except Exception:
            return 0

    # Track progress output
    for line in process.stdout:
        match = time_regex.search(line)
        if match and total_duration > 0:
            elapsed_time = match.group(1)
            seconds_done = calculate_seconds(elapsed_time)
            # Rough estimate based on file duration (note: since we are cutting, 
            # ffmpeg reports elapsed time relative to the new clip duration, not the old)
            print(f"{GREEN}Trimming in progress... (Processed: {elapsed_time}){RESET_COLOR}", end="\r")

    process.wait()

    if process.returncode == 0:
        print(f"\n{YELLOW}Success! Saved as: {output_file_name}{RESET_COLOR}")
    else:
        print(f"\n{RED}Error: FFmpeg failed to trim the video. Check your time format input.{RESET_COLOR}")

    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()