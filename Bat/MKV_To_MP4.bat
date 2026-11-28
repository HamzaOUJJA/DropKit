@echo off
for %%f in (*.mkv) do (
    echo Converting "%%f"...
    ffmpeg -i "%%f" -codec copy "%%~nf.mp4"
)
echo All conversions complete!
pause