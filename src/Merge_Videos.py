import subprocess
import os
import sys

# Get the current directory
if getattr(sys, 'frozen', False):
    current_directory = os.path.dirname(sys.executable)
else:
    current_directory = os.path.dirname(os.path.abspath(__file__))

# ANSI escape codes for colors
RESET_COLOR = "\033[0m"
GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
RED = "\033[1;31m"

# Supported video file extensions
video_extensions = [".mp4", ".mkv", ".avi", ".mov", ".flv"]

def merge_videos():
    # 1. Gather and sort video files alphabetically
    video_files = [
        f for f in os.listdir(current_directory) 
        if any(f.lower().endswith(ext) for ext in video_extensions)
    ]
    video_files.sort()  # Alphabetical sort

    if not video_files:
        print(f"{RED}No video files found in the directory.{RESET_COLOR}")
        return

    if len(video_files) < 2:
        print(f"{YELLOW}Only one video found. Nothing to merge.{RESET_COLOR}")
        return

    # 2. Create the temporary 'mylist.txt' for ffmpeg concat demuxer
    list_file_path = os.path.join(current_directory, "mylist.txt")
    
    print(f"{GREEN}Preparing to merge the following files in order:{RESET_COLOR}")
    with open(list_file_path, "w", encoding="utf-8") as f:
        for file_name in video_files:
            print(f" - {file_name}")
            # FFmpeg requires single quotes around filenames and escaping internal quotes
            safe_name = file_name.replace("'", "'\\''")
            f.write(f"file '{safe_name}'\n")

    # 3. Define output path
    output_filename = "merged_video_output.mp4"
    output_path = os.path.join(current_directory, output_filename)

    # 4. Run FFmpeg command
    # -f concat: use the concat demuxer
    # -safe 0: allow unsafe file paths (required for absolute paths or special chars)
    # -c copy: stream copy (no re-encoding, extremely fast)
    command = [
        "ffmpeg",
        "-f", "concat",
        "-safe", "0",
        "-i", list_file_path,
        "-c", "copy", 
        "-y",
        output_path
    ]

    print(f"\n{YELLOW}Merging... (this should be very fast){RESET_COLOR}")
    
    try:
        subprocess.run(command, check=True)
        print(f"{GREEN}\nSuccess! Merged file created: {output_filename}{RESET_COLOR}")
    except subprocess.CalledProcessError:
        print(f"{RED}\nError: FFmpeg failed to merge videos.{RESET_COLOR}")
        print("Note: All videos must have the same resolution and codecs to use '-c copy'.")
    finally:
        # 5. Clean up the temporary list file
        if os.path.exists(list_file_path):
            os.remove(list_file_path)

if __name__ == "__main__":
    merge_videos()