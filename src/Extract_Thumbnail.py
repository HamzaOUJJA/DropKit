import subprocess
import os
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

# Supported video formats
video_extensions = [".mp4", ".mkv", ".mov", ".avi", ".flv", ".wmv", ".webm", ".m4v"]

print(f"{BLUE}--- Starting Video Thumbnail Extraction ---{RESET_COLOR}")

for file_name in os.listdir(current_directory):
    if any(file_name.lower().endswith(ext) for ext in video_extensions):
        input_path = os.path.join(current_directory, file_name)
        base_name, _ = os.path.splitext(file_name)
        output_file_name = f"{base_name}.png"
        output_path = os.path.join(current_directory, output_file_name)

        # Method 1: Attempt to extract embedded thumbnail/cover art
        cmd_embedded = [
            "ffmpeg",
            "-i", input_path,
            "-map", "0:v:1?",
            "-vcodec", "mjpeg",
            "-y",
            output_path
        ]
        
        # Hide FFmpeg banner/logs to keep console clean
        result = subprocess.run(cmd_embedded, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

        # Check if Method 1 created a valid (non-empty) image
        success = os.path.exists(output_path) and os.path.getsize(output_path) > 0

        # Method 2: Fallback to capturing the first frame if no embedded cover exists
        if not success:
            if os.path.exists(output_path):
                os.remove(output_path)  # Clean empty artifact

            cmd_frame = [
                "ffmpeg",
                "-ss", "00:00:00",
                "-i", input_path,
                "-frames:v", "1",
                "-q:v", "2",
                "-y",
                output_path
            ]
            result_frame = subprocess.run(cmd_frame, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            success = os.path.exists(output_path) and os.path.getsize(output_path) > 0

        if success:
            print(f"{GREEN}Thumbnail created: {file_name} -> {output_file_name}{RESET_COLOR}")
        else:
            if os.path.exists(output_path):
                os.remove(output_path)
            print(f"{RED}Failed to extract thumbnail for: {file_name}{RESET_COLOR}")

print(f"{BLUE}--- All tasks complete ---{RESET_COLOR}")