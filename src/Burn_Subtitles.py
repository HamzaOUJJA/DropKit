import subprocess
import os
import re
import sys

# Get the current directory
if getattr(sys, 'frozen', False):
    current_directory = os.path.dirname(sys.executable)
else:
    current_directory = os.path.dirname(os.path.abspath(__file__))

# ANSI escape codes for colors
RESET_COLOR = "\033[0m"
BLUE = "\033[1;34m"
GREEN = "\033[1;32m"
RED = "\033[1;31m"
YELLOW = "\033[1;33m"

# Supported video file extensions
video_extensions = [".mp4", ".mkv", ".avi", ".mov", ".flv"]

def calculate_progress(time_string, total_duration):
    try:
        time_parts = list(map(float, time_string.split(":")))
        seconds = time_parts[0] * 3600 + time_parts[1] * 60 + time_parts[2]
        return (seconds / total_duration) * 100 if total_duration > 0 else 0
    except:
        return 0

# Loop through all files in the current directory
for file_name in os.listdir(current_directory):
    if any(file_name.endswith(ext) for ext in video_extensions):
        # Skip files that already have '_Sub' to avoid infinite loops/double processing
        if "_Sub" in file_name:
            continue

        base_name, ext = os.path.splitext(file_name)
        input_path = os.path.join(current_directory, file_name)
        srt_path = os.path.join(current_directory, f"{base_name}.srt")
        
        # Check if the subtitle file exists
        if not os.path.exists(srt_path):
            print(f"{RED}Skipping {file_name}: No matching .srt found.{RESET_COLOR}")
            continue

        output_file_name = f"{base_name}_Sub{ext}"
        output_path = os.path.join(current_directory, output_file_name)

        # Get the duration of the video using ffprobe
        ffprobe_cmd = [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", input_path
        ]
        result = subprocess.run(ffprobe_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            total_duration = float(result.stdout.strip())
        except ValueError:
            print(f"Could not determine duration for {file_name}. Skipping...")
            continue

        # ffmpeg command with subtitle filter
        # Note: subtitles filter needs forward slashes or escaped backslashes on Windows
        safe_srt_path = srt_path.replace("\\", "/").replace(":", "\\:")
        
        command = [
            "ffmpeg",
            "-i", input_path,
            "-vf", f"subtitles='{safe_srt_path}'", # This burns the subs into the video stream
            "-c:v", "libx264",
            "-preset", "fast",
            "-c:a", "aac",
            "-y",
            output_path
        ]

        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )

        time_regex = re.compile(r"time=(\d+:\d+:\d+\.\d+)")

        for line in process.stdout:
            match = time_regex.search(line)
            if match:
                elapsed_time = match.group(1)
                progress = calculate_progress(elapsed_time, total_duration)
                truncated_file_name = (file_name[:15] + '..') if len(file_name) > 15 else file_name
                print(f"{GREEN}Burning Subs: {truncated_file_name} {RED}{progress:.2f}%{RESET_COLOR}", end="\r")

        process.wait()
        print(f"{YELLOW}\nDone: {output_file_name}{RESET_COLOR}")