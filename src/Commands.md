in the download_MP4 if the yt-dlp changes, upgraded with pip in the venv then i need to recreate the executable




=============================================================================================
for file in ./Folder/*.mkv; do ffmpeg -i "$file" -codec copy "${file%.mkv}.mp4"; done
=============================================================================================
to turn a video to tiktok size
ffmpeg -i _01.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -c:a copy 01.mp4
=============================================================================================
To Download youtube video with 4k
yt-dlp -f "bestvideo[height<=2160]+bestaudio" Video_URL1 Video_URL2 Video_URL3
=============================================================================================
To download part of youtube video 
yt-dlp -f "bestvideo[height<=2160]+bestaudio" --download-sections "*10:00-11:30" URL
=============================================================================================
To download youtube playlist with specifying elements to download
yt-dlp -f "bestvideo[height<=2160]+bestaudio" Playlist_URL
yt-dlp -f "bestvideo[height<=2160]+bestaudio" --playlist-items 31-50 Playlist_URL
=============================================================================================
To download youtube thumbnails 
yt-dlp --write-thumbnail --skip-download <YouTube URL>
yt-dlp --write-thumbnail --skip-download -o "%(playlist_index)02d.%(ext)s" <YouTube Playlist URL>
=============================================================================================
for asmr
yt-dlp --playlist-items "1-end" --download-sections "*10:00-11:00" -f bestvideo+bestaudio -o "%(playlist_index)s.mp4" <playlist_url> --postprocessor-args "-vf 'scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2'"
=============================================================================================
MKV to MP4 
ffmpeg -i Egg2025_1.mkv -codec copy Egg2025_1.mp4
=============================================================================================
Extract subtitles
ffmpeg -i 01.mp4 -map 0:2 01.srt
=============================================================================================
npx npm-check-updates -u
=============================================================================================
pyinstaller --onefile Download_MP4.py 

chflags uchg MP3_Converter
