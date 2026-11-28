import os
import sys
import shutil


def check_ffmpeg():
    """Check ffmpeg is available. Required for audio conversion."""
    if not shutil.which("ffmpeg"):
        print("ERROR: ffmpeg is not installed or not in PATH.")
        print("Download it from https://ffmpeg.org/download.html")
        print("Then add it to your system PATH and re-run.")
        input("\nPress Enter to exit...")
        sys.exit(1)


def download_mp3(url: str, output_dir: str):
    """Download a YouTube video as MP3 using yt-dlp as a library."""
    try:
        import yt_dlp
    except ImportError:
        print("ERROR: yt-dlp is not installed.")
        if not getattr(sys, "frozen", False):
            print("Run: pip install yt-dlp")
        else:
            print("Rebuild the executable with yt-dlp installed in your environment.")
        input("\nPress Enter to exit...")
        sys.exit(1)

    output_template = os.path.join(output_dir, "%(title)s.%(ext)s")

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_template,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "0",  # 0 = best quality
            }
        ],
    }

    print()
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    print(f"\nDone! MP3 saved in: {output_dir}")


def main():
    print("YouTube MP3 Downloader")
    print("======================")

    check_ffmpeg()

    url = input("Enter the YouTube URL: ").strip()
    if not url:
        print("Error: No URL provided.")
        input("\nPress Enter to exit...")
        sys.exit(1)

    # Save next to the .exe (frozen) or next to the .py script
    if getattr(sys, "frozen", False):
        output_dir = os.path.dirname(sys.executable)
    else:
        output_dir = os.path.dirname(os.path.abspath(__file__))

    try:
        download_mp3(url, output_dir)
    except Exception as e:
        print(f"\nDownload failed: {e}")
        print("Make sure the URL is valid and the video is not private or age-restricted.")

    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()