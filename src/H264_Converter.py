import subprocess
import os
import re
import sys

# Get the current directory (where the script is located or the executable is running from)
if getattr(sys, 'frozen', False):  # If running as a PyInstaller executable
    current_directory = os.path.dirname(sys.executable)
else:  # If running as a Python script
    current_directory = os.path.dirname(os.path.abspath(__file__))

# ANSI escape codes for colors
RESET_COLOR = "\033[0m"
BLUE = "\033[1;34m"
GREEN = "\033[1;32m"
RED = "\033[1;31m"
YELLOW = "\033[1;33m"

# Supported video file extensions
video_extensions = [".mp4", ".mkv", ".avi", ".mov", ".flv"]

# Function to calculate percentage
def calculate_progress(time_string, total_duration):
    time_parts = list(map(float, time_string.split(":")))
    seconds = time_parts[0] * 3600 + time_parts[1] * 60 + time_parts[2]
    return (seconds / total_duration) * 100 if total_duration > 0 else 0

# Loop through all files in the current directory
for file_name in os.listdir(current_directory):
    # Check if the file has a video extension
    if any(file_name.endswith(ext) for ext in video_extensions):
        input_path = os.path.join(current_directory, file_name)

        # Create the output file name with '_h264' at the end
        base_name, ext = os.path.splitext(file_name)
        output_file_name = f"{base_name}_h264{ext}"
        output_path = os.path.join(current_directory, output_file_name)

        # Get the duration of the video using ffprobe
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
            print(f"Could not determine duration for {file_name}. Skipping...")
            continue

        # ffmpeg command to convert the codec to H.264
        command = [
            "ffmpeg",
            "-i", input_path,  # Input file
            "-c:v", "libx264",  # Video codec: H.264

            # Encoding preset: Controls speed vs. compression efficiency.
            # Available options (from fastest to slowest):
            # "ultrafast"  - Fastest encoding, lowest compression (largest file size).
            # "superfast"  - Very fast encoding, low compression.
            # "veryfast"   - Fast encoding, medium-low compression.
            # "faster"     - Faster encoding, medium compression.
            # "fast"       - Fast encoding, medium-high compression.
            # "medium"     - Balanced speed/compression (default).
            # "slow"       - Slower encoding, better compression (smaller file size).
            # "slower"     - Very slow encoding, even better compression.
            # "veryslow"   - Slowest encoding, highest compression (smallest file size).
            "-preset", "fast",  # Default: Balanced speed and compression

            "-c:a", "aac",  # Re-encode audio to AAC
            "-y",  # Overwrite output without asking
            output_path  # Output file
        ]

        # Run the ffmpeg command and capture progress
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )

        # Regex to parse the time progress from ffmpeg output
        time_regex = re.compile(r"time=(\d+:\d+:\d+\.\d+)")

        for line in process.stdout:
            match = time_regex.search(line)
            if match:
                elapsed_time = match.group(1)
                progress = calculate_progress(elapsed_time, total_duration)

                # Limit file_name to 15 characters
                truncated_file_name = (file_name[:15] + '..') if len(file_name) > 15 else file_name

                # Print the processing and progress in a single line
                print(f"{GREEN}Processing: {truncated_file_name} {RED}{progress:.2f}%{RESET_COLOR}", end="\r")

        process.wait()
        print(f"{YELLOW}\nDone!{RESET_COLOR}")
