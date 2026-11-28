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

VIDEO_EXTENSIONS = (".mp4", ".mkv", ".avi", ".mov", ".flv", ".wmv")

def get_video_files():
    return [f for f in os.listdir(current_directory) if f.lower().endswith(VIDEO_EXTENSIONS)]

def format_seconds_to_hhmmss(seconds):
    """Converts raw seconds into a clean HH:MM:SS format for FFmpeg."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:06.3f}"

def run_ffmpeg_trim(input_path, start, end, output_path):
    """Executes the FFmpeg command to trim a single segment safely."""
    command = [
        "ffmpeg",
        "-ss", str(start),
        "-to", str(end),
        "-i", input_path,
        "-c", "copy",
        "-y",
        output_path
    ]
    
    # Using subprocess.run with stdout/stderr piped to DEVNULL 
    # prevents the operating system buffer from filling up and freezing.
    result = subprocess.run(
        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    
    return result.returncode == 0

def main():
    print(f"{BLUE}=== Advanced Multi-Trim Video Tool ==={RESET_COLOR}\n")
    
    video_files = get_video_files()
    if not video_files:
        print(f"{RED}No video files found in:{RESET_COLOR} {current_directory}")
        input("\nPress Enter to exit...")
        sys.exit()

    # Video Selection
    print(f"{YELLOW}Available videos:{RESET_COLOR}")
    for idx, file_name in enumerate(video_files, 1):
        print(f"  [{idx}] {file_name}")
        
    while True:
        try:
            choice = int(input(f"\nSelect a video number (1-{len(video_files)}): "))
            if 1 <= choice <= len(video_files):
                selected_file = video_files[choice - 1]
                break
            print(f"{RED}Invalid selection.{RESET_COLOR}")
        except ValueError:
            print(f"{RED}Please enter a valid number.{RESET_COLOR}")

    input_path = os.path.join(current_directory, selected_file)
    base_name, ext = os.path.splitext(selected_file)

    # Fetch Total Duration
    ffprobe_cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        input_path
    ]
    try:
        result = subprocess.run(ffprobe_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        total_duration = float(result.stdout.strip())
        print(f"Total Video Duration: {GREEN}{format_seconds_to_hhmmss(total_duration)}{RESET_COLOR} ({total_duration:.2f} seconds)")
    except Exception:
        print(f"{RED}Could not read video duration accurately with ffprobe. Exiting.{RESET_COLOR}")
        input("\nPress Enter to exit...")
        sys.exit()

    # Get Number of Trims
    while True:
        try:
            num_trims = int(input(f"\nHow many video clips do you want to produce? "))
            if num_trims > 0:
                break
            print(f"{RED}Please enter a number greater than 0.{RESET_COLOR}")
        except ValueError:
            print(f"{RED}Please enter a valid integer.{RESET_COLOR}")

    # Choose Trim Method
    while True:
        mode = input("Choose trim style - [A]utomatic split or [M]anual timestamps? (A/M): ").strip().lower()
        if mode in ['a', 'm', 'automatic', 'manual']:
            is_auto = mode.startswith('a')
            break
        print(f"{RED}Invalid input. Please enter 'A' for automatic or 'M' for manual.{RESET_COLOR}")

    # Processing Segments
    print(f"\n{BLUE}Preparing cuts...{RESET_COLOR}")
    
    if is_auto:
        # Calculate mathematically perfect equal chunks
        chunk_duration = total_duration / num_trims
        for i in range(num_trims):
            start_time = i * chunk_duration
            end_time = (i + 1) * chunk_duration
            
            output_file_name = f"{base_name}_part_{i+1}{ext}"
            output_path = os.path.join(current_directory, output_file_name)
            
            print(f"Cutting Part {i+1}/{num_trims} ({start_time:.1f}s to {end_time:.1f}s)... ", end="")
            success = run_ffmpeg_trim(input_path, start_time, end_time, output_path)
            
            if success:
                print(f"{GREEN}Done!{RESET_COLOR}")
            else:
                print(f"{RED}Failed{RESET_COLOR}")

    else:
        # Manual Timestamp Gathering Loop
        print(f"Tip: Timestamps can be written as seconds ({YELLOW}90{RESET_COLOR}) or time stamps ({YELLOW}00:01:30{RESET_COLOR})")
        for i in range(num_trims):
            print(f"\n--- {YELLOW}Configuring Clip {i+1} of {num_trims}{RESET_COLOR} ---")
            start_time = input(f"Enter START time for clip {i+1}: ").strip()
            end_time = input(f"Enter FINISH time for clip {i+1}: ").strip()
            
            output_file_name = f"{base_name}_trim_{i+1}{ext}"
            output_path = os.path.join(current_directory, output_file_name)
            
            print(f"Processing manual cut {i+1}... ", end="")
            success = run_ffmpeg_trim(input_path, start_time, end_time, output_path)
            
            if success:
                print(f"{GREEN}Saved as {output_file_name}!{RESET_COLOR}")
            else:
                print(f"{RED}Failed. Check your timestamp inputs.{RESET_COLOR}")

    print(f"\n{GREEN}=== All operations finished ==={RESET_COLOR}")
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()