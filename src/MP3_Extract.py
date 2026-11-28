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

# Supported video formats for extraction
video_extensions = [".mp4", ".mkv", ".mov", ".avi", ".flv", ".wmv", ".webm", ".m4v"]

def calculate_progress(time_string, total_duration):
    try:
        # Split by ':' and handle the potential decimal in seconds
        time_parts = list(map(float, time_string.split(":")))
        # hours * 3600 + minutes * 60 + seconds
        seconds = time_parts[0] * 3600 + time_parts[1] * 60 + time_parts[2]
        return (seconds / total_duration) * 100 if total_duration > 0 else 0
    except Exception:
        return 0

print(f"{BLUE}--- Starting Video to MP3 Extraction ---{RESET_COLOR}")

# Loop through files
for file_name in os.listdir(current_directory):
    if any(file_name.lower().endswith(ext) for ext in video_extensions):
        input_path = os.path.join(current_directory, file_name)
        base_name, _ = os.path.splitext(file_name)
        output_file_name = f"{base_name}.mp3"
        output_path = os.path.join(current_directory, output_file_name)

        # Get duration using ffprobe
        ffprobe_cmd = [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            input_path
        ]
        
        result = subprocess.run(ffprobe_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        try:
            total_duration = float(result.stdout.strip())
        except (ValueError, TypeError):
            print(f"{RED}Could not get duration for {file_name}. Skipping...{RESET_COLOR}")
            continue

        # Build ffmpeg command
        # -vn: Disables video recording (extracts audio only)
        # -acodec libmp3lame: Uses the MP3 encoder
        # -q:a 2: Sets variable bitrate (VBR) high quality (~190 kbps). Use 0 for max quality.
        command = [
            "ffmpeg",
            "-i", input_path,
            "-vn",  
            "-acodec", "libmp3lame",
            "-q:a", "2", 
            "-y",  
            output_path
        ]

        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding='utf-8'
        )

        time_regex = re.compile(r"time=(\d+:\d+:\d+\.\d+)")

        for line in process.stdout:
            match = time_regex.search(line)
            if match:
                elapsed_time = match.group(1)
                progress = calculate_progress(elapsed_time, total_duration)
                # Ensure progress doesn't exceed 100% due to slight float inaccuracies
                progress = min(progress, 100.0)
                truncated_file = (file_name[:15] + '..') if len(file_name) > 15 else file_name
                print(f"{GREEN}Extracting: {truncated_file} {RED}{progress:.2f}%{RESET_COLOR}", end="\r")

        process.wait()
        if process.returncode == 0:
            print(f"{YELLOW}\nFinished: {file_name} -> {output_file_name}{RESET_COLOR}")
        else:
            print(f"{RED}\nError processing: {file_name}{RESET_COLOR}")

print(f"{BLUE}--- All tasks complete ---{RESET_COLOR}")