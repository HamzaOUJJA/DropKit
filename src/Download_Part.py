import subprocess
import os
import sys

def main():
    print("YouTube Partial Video Downloader (via yt-dlp)")
    print("==============================================")

    # User inputs
    url = input("Enter the YouTube URL: ").strip()
    resolution = input("Enter the resolution (e.g., 720, 1080): ").strip()
    start_time = input("Enter the start time (HH:MM:SS): ").strip()
    end_time = input("Enter the end time (HH:MM:SS): ").strip()

    # Get the current script or executable directory
    if getattr(sys, 'frozen', False):
        current_dir = os.path.dirname(sys.executable)
    else:
        current_dir = os.path.dirname(os.path.abspath(__file__))

    # Save the output file with a template
    output_template = os.path.join(current_dir, "%(title)s [%(id)s] - clipped.%(ext)s")

    # yt-dlp command to download only a segment
    command = [
        'python3', '-m', 'yt_dlp',
        '-f', f'bestvideo[height<={resolution}]+bestaudio/best',
        '--download-sections', f"*{start_time}-{end_time}",
        '--merge-output-format', 'mp4',
        '-o', output_template,
        url
    ]

    try:
        print("Downloading the specified section...")
        subprocess.run(command, check=True)
        print(f"Download complete! Video saved in: {current_dir}")
    except subprocess.CalledProcessError as e:
        print(f"Error during yt-dlp execution: {e}")
    except FileNotFoundError:
        print("Error: yt-dlp or ffmpeg is not installed or not found in PATH.")

if __name__ == "__main__":
    main()
