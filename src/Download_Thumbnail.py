import os
import sys
import yt_dlp

def main():
    print("YouTube Thumbnail Downloader")
    print("============================")

    url = input("Enter the YouTube URL: ").strip()

    # Determine the directory where the script/executable is running
    if getattr(sys, 'frozen', False):
        current_dir = os.path.dirname(sys.executable)
    else:
        current_dir = os.path.dirname(os.path.abspath(__file__))

    # Template to save the thumbnail with the video title as the filename
    output_template = os.path.join(current_dir, "%(title)s.%(ext)s")

    ydl_opts = {
        'writethumbnail': True,        # Tells yt_dlp to grab the thumbnail
        'skip_download': True,         # Critical: Stops yt_dlp from downloading the actual video
        'outtmpl': output_template,    # Saves it in the same directory as your original script
        'verbose': False                # Cleaned up output, change to True if debugging
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Extract video info to access thumbnail data
            info_dict = ydl.extract_info(url, download=True)
            
            # YouTube usually provides thumbnails in .webp or .jpg format
            # yt_dlp automatically downloads the maximum resolution available (maxresdefault)
            print(f"\nDownload complete! Thumbnail saved in: {current_dir}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()