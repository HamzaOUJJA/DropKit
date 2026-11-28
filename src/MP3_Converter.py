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

# Supported audio formats
audio_extensions = [".wav", ".flac", ".m4a", ".aac", ".ogg", ".aiff", ".alac"]

def calculate_progress(time_string, total_duration):
    try:
        time_parts = list(map(float, time_string.split(":")))
        seconds = time_parts[0] * 3600 + time_parts[1] * 60 + time_parts[2]
        return (seconds / total_duration) * 100 if total_duration > 0 else 0
    except Exception:
        return 0

# Loop through files
for file_name in os.listdir(current_directory):
    if any(file_name.lower().endswith(ext) for ext in audio_extensions):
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
        except ValueError:
            print(f"{RED}Could not get duration for {file_name}. Skipping...{RESET_COLOR}")
            continue

        # Build ffmpeg command
        command = [
            "ffmpeg",
            "-i", input_path,
            "-vn",  # No video
            "-codec:a", "libmp3lame",
            "-qscale:a", "0",  # Best quality
            "-y",  # Overwrite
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
                truncated_file = (file_name[:15] + '..') if len(file_name) > 15 else file_name
                print(f"{GREEN}Converting: {truncated_file} {RED}{progress:.2f}%{RESET_COLOR}", end="\r")

        process.wait()
        print(f"{YELLOW}\nFinished: {file_name} -> {output_file_name}{RESET_COLOR}")
