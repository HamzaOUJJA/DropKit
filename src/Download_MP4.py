

# import os
# import sys
# import yt_dlp

# def main():
#     print("YouTube Downloader")
#     print("==================")

#     url = input("Enter the YouTube URL: ").strip()
#     resolution = input("Enter the resolution (e.g., 720, 1080): ").strip()

#     if getattr(sys, 'frozen', False):
#         current_dir = os.path.dirname(sys.executable)
#     else:
#         current_dir = os.path.dirname(os.path.abspath(__file__))

#     output_template = os.path.join(current_dir, "%(title)s.%(ext)s")

#     ydl_opts = {
#         'format': f'bestvideo[height<={resolution}]+bestaudio[ext=m4a]/bestvideo+bestaudio/best',
#         'merge_output_format': 'mp4',
#         'outtmpl': output_template,
#         'verbose': False
#     }

#     try:
#         with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#             ydl.download([url])

#         print(f"\nDownload complete! Video saved in: {current_dir}")

#     except Exception as e:
#         print(f"Error: {e}")

# if __name__ == "__main__":
#     main()



import os
import sys
import yt_dlp


def main():
    print("YouTube Downloader")
    print("==================")

    url = input("Enter the YouTube URL: ").strip()
    resolution = input("Enter the resolution (e.g., 720, 1080): ").strip()

    # Use the .bat file's directory (%~dp0) if passed, otherwise current working directory
    if len(sys.argv) > 1 and sys.argv[1].strip():
        output_dir = os.path.abspath(sys.argv[1].strip().strip('"'))
    else:
        output_dir = os.getcwd()

    os.makedirs(output_dir, exist_ok=True)
    output_template = os.path.join(output_dir, "%(title)s.%(ext)s")

    ydl_opts = {
        "format": f"bestvideo[height<={resolution}]+bestaudio[ext=m4a]/bestvideo+bestaudio/best",
        "merge_output_format": "mp4",
        "outtmpl": output_template,
        "verbose": False,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        print(f"\nDownload complete! Video saved in: {output_dir}")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()