# Commands

A collection of small Python tools for everyday media chores: converting, compressing, trimming and merging video/audio, downloading from YouTube, and renaming or converting images.

Most tools are "drop-in" tools: **copy the script or its `.exe` into a folder, double-click it, and it processes every matching file in that folder.** Original files are never overwritten unless a tool explicitly says so (and asks first).

## Project layout

| Folder | Contents |
|---|---|
| [src/](src/) | Python source of every tool, plus [Commands.md](src/Commands.md) (a cheat sheet of useful one-off `ffmpeg` / `yt-dlp` commands) |
| [Executables/](Executables/) | Ready-to-use Windows `.exe` builds of most tools (plus `Download_MP4.bat`) |
| [Bat/](Bat/) | Plain batch-file versions of some tools |
| `build/`, `dist/` | Temporary PyInstaller build output — safe to delete |

## Requirements

| Needed for | Requirement |
|---|---|
| All video/audio tools | [FFmpeg](https://ffmpeg.org/download.html) — `ffmpeg` and `ffprobe` must be on your `PATH` |
| YouTube tools | `pip install yt-dlp` |
| Image tools | `pip install pillow` |
| HEIC/HEIF images (optional) | `pip install pillow-heif` |
| Drive_Sync | `pip install colorama` |
| Building `.exe` files | `pip install pyinstaller` |

The `.exe` files already contain their Python libraries, but the video/audio ones still need FFmpeg installed.

## How "current folder" works

Almost every script finds its working folder like this:

- run as a `.py` script → the folder the **script** lives in
- run as a PyInstaller `.exe` → the folder the **.exe** lives in

So you place the tool next to your files, not the other way round. Exceptions are noted per tool below.

---

## Video tools

### Burn_Subtitles.py
Permanently burns (hard-codes) subtitles into videos.
- **Looks for:** `.mp4 .mkv .avi .mov .flv` videos that have a matching `.srt` with the same name (`movie.mp4` + `movie.srt`).
- **Does:** re-encodes the video with H.264 (`fast` preset) and AAC audio, drawing the subtitles onto the picture.
- **Output:** `movie_Sub.mp4`. Videos without an `.srt` are skipped; files already containing `_Sub` are ignored.
- Shows a live percentage progress bar.

### Subtitles_Embed.py
Adds subtitles as a separate, toggleable track (soft subs) — no re-encoding, so it's fast and lossless.
- **Looks for:** the same video + matching `.srt` pairs as Burn_Subtitles.
- **Does:** copies all streams and adds the `.srt` as a subtitle track (`mov_text` for MP4/MOV, `srt` for others). The track is tagged as French (`language=fre`) — change that line in the script for another language.
- **Output:** `movie_Sub.mp4`.

### extract_subtitles.py
Pulls a subtitle track out of MP4 files.
- **Looks for:** `.mp4` files next to the script.
- **Does:** extracts stream `0:2` (the third stream in the file, usually the first subtitle track) to WebVTT.
- **Output:** `movie.vtt`.
- Only works as a `.py` script (it uses the script's own location); if your subtitle track is at a different index, change `0:2`.

### H264_Converter.py
Re-encodes videos to H.264 for maximum compatibility.
- **Looks for:** `.mp4 .mkv .avi .mov .flv`.
- **Does:** video → H.264 (`fast` preset), audio → AAC. The script comments list every preset from `ultrafast` to `veryslow` if you want smaller files at the cost of speed.
- **Output:** `movie_h264.mp4`, with a progress bar.

### Change_Bitrate.py
Re-encodes videos to H.264 at a bitrate you choose (useful for shrinking videos).
- **Asks for:** a target bitrate, e.g. `1000` or `1000k`.
- **Does:** video → H.264 at that bitrate (`medium` preset); audio is copied untouched.
- **Output:** `movie_h264_1000k.mp4`, with a progress bar.

### MKV_to_MP4.py
Converts MKV files to MP4 without re-encoding (container swap, near-instant, no quality loss).
- **Looks for:** files containing `.mkv`.
- **Output:** `movie.mp4`.
- Prints debug lines for every file it checks. The same job is done by [Bat/MKV_To_MP4.bat](Bat/MKV_To_MP4.bat), a plain batch file you can drop into any folder.

### Trim_Video.py
Cuts one section out of a video.
- **Asks for:** which video (from a numbered list), then a start and end time — as seconds (`90`) or `HH:MM:SS` (`00:01:30`).
- **Does:** stream copy (no re-encoding), so it is very fast. Cuts snap to the nearest keyframe, so they may be off by a fraction of a second.
- **Output:** `movie_trimmed.mp4`.

### Multi_Trim_Video.py
Cuts one video into several clips.
- **Asks for:** which video, how many clips, then a mode:
  - **[A]utomatic** — splits the video into N equal parts → `movie_part_1.mp4`, `movie_part_2.mp4`, …
  - **[M]anual** — asks for a start/end time for each clip → `movie_trim_1.mp4`, `movie_trim_2.mp4`, …
- Stream copy, so it's fast; same keyframe note as Trim_Video.

### Merge_Video.py
Joins all videos in the folder into one, with a confirmation step.
- **Looks for:** `.mp4 .mkv .avi .mov .flv .wmv`, sorted alphabetically (name them `01`, `02`, … to control the order).
- **Does:** shows the order, asks `y/n`, then concatenates with stream copy (no re-encoding).
- **Output:** `merged_output.<ext of first video>`.
- All videos must share the same resolution, frame rate and codecs.

### Merge_Videos.py
A simpler, no-questions version of Merge_Video.
- Same alphabetical concatenation, but starts immediately with no confirmation.
- **Output:** always `merged_video_output.mp4`.

### Extract_Thumbnail.py
Saves a thumbnail image for every video.
- **Looks for:** `.mp4 .mkv .mov .avi .flv .wmv .webm .m4v`.
- **Does:** first tries to extract the embedded cover art; if there is none, grabs the very first frame instead.
- **Output:** `movie.png`.

### MP4_MP3_Merge.py
Replaces a video's audio with an MP3.
- **Looks for:** pairs with the same name — `clip.mp4` + `clip.mp3`.
- **Does:** keeps the video stream as-is, uses the MP3 as the audio (converted to AAC), and stops at whichever is shorter.
- **Output:** `clip_combined.mp4`. MP4s without a matching MP3 are silently skipped.

---

## Audio tools

### MP3_Extract.py
Extracts the audio from videos as MP3.
- **Looks for:** `.mp4 .mkv .mov .avi .flv .wmv .webm .m4v`.
- **Does:** drops the video and encodes the audio to MP3 (VBR quality 2, roughly 190 kbps).
- **Output:** `movie.mp3`, with a progress bar.

### MP3_Converter.py
Converts other audio formats to MP3.
- **Looks for:** `.wav .flac .m4a .aac .ogg .aiff .alac`.
- **Does:** encodes to MP3 at the highest VBR quality (`-qscale:a 0`).
- **Output:** `song.mp3`, with a progress bar.

### WAV_to_MP3.py
An older, WAV-only version of MP3_Converter.
- **Looks for:** files containing `.wav`.
- **Does:** encodes to MP3 at VBR quality 2.
- **Output:** `song.mp3`. Prints debug lines for every file it checks. MP3_Converter is the better choice.

### MP3_Compress.py
Shrinks MP3 files.
- **Looks for:** `.mp3`.
- **Does:** re-encodes at a fixed bitrate — `96k` by default (change `target_bitrate` at the top of the script).
- **Output:** `song_compressed.mp3`, with a progress bar.

---

## YouTube tools

All of these need `yt-dlp` (and FFmpeg, for merging video + audio or converting to MP3).

### Download_MP4.py
Downloads a YouTube video as MP4.
- **Asks for:** the URL and a maximum resolution (`720`, `1080`, `2160`, …).
- **Does:** downloads the best video up to that height plus the best audio, merged into MP4.
- **Output:** `<video title>.mp4`.
- **Where it saves:** the folder passed as the first argument, otherwise the current working directory.
- This one is run through [Executables/Download_MP4.bat](Executables/Download_MP4.bat) instead of an `.exe`. The `.bat` runs the script with the Python from the `venv` virtual environment and saves next to the `.bat`. Because it isn't frozen, upgrading yt-dlp (`pip install -U yt-dlp` in the venv) takes effect immediately with no rebuild. If you move the project, update the two paths inside the `.bat`.

### Download_MP3.py
Downloads a YouTube video's audio as MP3.
- **Asks for:** the URL.
- **Does:** checks FFmpeg is installed, downloads the best audio and converts it to MP3 at the best quality.
- **Output:** `<video title>.mp3` next to the script/exe.

### Download_Part.py
Downloads only a section of a YouTube video.
- **Asks for:** URL, max resolution, start time and end time (`HH:MM:SS`).
- **Output:** `<title> [<video id>] - clipped.mp4` next to the script.
- It runs yt-dlp through `python3 -m yt_dlp`, so it needs a `python3` command with yt-dlp installed.

### Download_Thumbnail.py
Downloads a YouTube video's thumbnail without downloading the video.
- **Asks for:** the URL.
- **Output:** `<video title>.webp` (or `.jpg`) at the highest resolution available, next to the script/exe.

---

## Image tools

### Image_Compressor.py
Compresses every image in the folder, keeping the original format.

| Format | Method |
|---|---|
| JPG / JPEG / JFIF | Quality 70, optimized, progressive; EXIF (incl. rotation) kept |
| PNG | Lossless max compression (set `PNG_LOSSY = True` for 256-color, much smaller output) |
| WebP | Quality 70 |
| TIFF | Lossless deflate |
| BMP | Saved as lossless PNG → `name_bmp_compressed.png` |
| GIF | Optimized; animations kept |
| HEIC / HEIF | Quality 60 (only if `pillow-heif` is installed) |

- **Output:** `name_compressed.<ext>`. Shows size before → after for each file and a total at the end.
- Files already ending in `_compressed` are ignored, and if a compressed copy would be larger than the original it is deleted and reported as "already optimized".
- All quality values are constants at the top of the script.

### IMG_Compress.py
The older, simpler compressor (JPG at quality 70 and PNG only). Superseded by Image_Compressor.

### Png_Converter.py
Truly converts images to PNG (re-encodes the pixels, unlike Png_Rename).
- **Looks for:** `.png .jpg .jpeg .heic .webp .bmp .tiff .tif .gif .jfif` (HEIC needs `pillow-heif`).
- **Asks:** to confirm, and whether to **delete the originals** after a successful conversion.
- **Does:** keeps transparency where the source has it; otherwise converts to RGB.
- **Output:** `name.png`. Skips a file if a PNG with that name already exists.

### Png_Rename.py
Changes image file **extensions** to `.png` — it only renames, it does not convert the image data. Useful when a program just needs the `.png` name; use Png_Converter for a real conversion.
- **Looks for:** `.jpg .jpeg .heic .webp .bmp .tiff .tif .gif .jfif`.
- Asks to confirm first and never overwrites an existing file.

### Jpg_Rename.py
Same as Png_Rename, but renames to `.jpg`.
- **Looks for:** `.png .heic .jpeg .webp .bmp .tiff .tif .gif .jfif`.
- Again, only the extension changes, not the image data. (Its on-screen message says ".png", but files are renamed to `.jpg`.)

### Rename_Number_Img.py
Renames images into a numbered sequence: `01.png`, `02.png`, `03.png`, …
- **Looks for:** `.png .jpg .jpeg .webp .bmp .tiff .gif .jfif` that aren't already numbered.
- **Does:** finds the highest existing number (e.g. `07.png`) and continues from there, ordering new images by modification time (oldest first). Asks to confirm.
- Run it again after adding new images and they are appended to the end of the sequence.
- Every file gets a `.png` extension regardless of its real format (rename only, no conversion).

---

## File-management tools

### Dot_Delete.py
Deletes macOS `._` metadata files (e.g. `._photo.jpg`) that appear on USB drives and network shares used by a Mac.
- **Scans:** the tool's folder **and all subfolders**.
- Deletes immediately, without asking, and prints a count at the end.

### Drive_Sync.py
One-way copy from Google Drive to a local drive.
- **Source / destination:** hard-coded at the top — `G:\My Drive` → `D:\`. Edit `SOURCE_DIR` and `DEST_DIR` to change them.
- **Does:** walks the whole source tree, recreates missing folders, and copies only files that don't exist in the destination yet (it doesn't update changed files and never deletes anything).
- Doesn't depend on where it's run from.

### Music_Copy.py
Flattens a music library into a single folder.
- **Paths:** hard-coded — copies everything under `G:\My Drive\♫` (except the `Shorts` subfolder) into `G:\My Drive\♫-All`.
- **Does:** asks to confirm, then copies every file into the one destination folder, preserving dates. Name clashes get a suffix (`song_1.mp3`, `song_2.mp3`, …).

### Jupyter_Notebook.py
Starts Jupyter Notebook from the virtual environment in `~/Desktop/github/venv`.
- Written for macOS/Linux (it uses `bin/activate` and `/bin/bash`), so it won't work on Windows as-is.

---

## Building an executable

From the project root:

```
python -m PyInstaller --onefile --distpath Executables --workpath build --specpath build src\<Script_Name>.py
```

- `--onefile` produces a single `.exe`; `--distpath Executables` puts it straight into the Executables folder.
- For Image_Compressor or Png_Converter with HEIC support, install `pillow-heif` and add `--collect-all pillow_heif`.
- Rebuild a tool whenever you change its script or want a newer library version (e.g. after a yt-dlp update) baked in.

## Not yet built as executables

`Change_Bitrate`, `Download_Part`, `H264_Converter`, `IMG_Compress`, `Jupyter_Notebook`, `Subtitles_Embed`, `WAV_to_MP3` and `extract_subtitles` currently exist only as `.py` scripts. Run them with `python src\<name>.py` (after copying them next to your files), or build them with the command above.
