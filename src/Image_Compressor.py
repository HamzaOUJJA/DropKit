import os
import sys
from PIL import Image, ImageSequence

# Enable HEIC/HEIF support if pillow-heif is installed
try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
    HEIF_SUPPORTED = True
except ImportError:
    HEIF_SUPPORTED = False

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

# Compression settings (change if needed)
JPEG_QUALITY = 70      # 1-95, lower = smaller file
WEBP_QUALITY = 70      # 1-100, lower = smaller file
HEIC_QUALITY = 60      # 1-100, lower = smaller file
PNG_LOSSY = False      # True = reduce PNGs to 256 colors (much smaller, slight quality loss)

SUFFIX = "_compressed"

SUPPORTED_FORMATS = (".jpg", ".jpeg", ".jfif", ".png", ".webp", ".bmp",
                     ".tif", ".tiff", ".gif")
if HEIF_SUPPORTED:
    SUPPORTED_FORMATS += (".heic", ".heif")


def format_size(num_bytes):
    for unit in ("B", "KB", "MB", "GB"):
        if num_bytes < 1024:
            return f"{num_bytes:.1f} {unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f} TB"


def compress_image(input_path, output_path, ext):
    with Image.open(input_path) as img:
        exif = img.info.get("exif")
        icc = img.info.get("icc_profile")
        extra = {}
        if exif:
            extra["exif"] = exif
        if icc:
            extra["icc_profile"] = icc

        if ext in (".jpg", ".jpeg", ".jfif"):
            img.convert("RGB").save(output_path, "JPEG", quality=JPEG_QUALITY,
                                    optimize=True, progressive=True, **extra)

        elif ext == ".png":
            if PNG_LOSSY:
                has_alpha = img.mode in ("RGBA", "LA") or "transparency" in img.info
                img = img.convert("RGBA" if has_alpha else "RGB")
                method = Image.Quantize.FASTOCTREE if has_alpha else Image.Quantize.MEDIANCUT
                img = img.quantize(colors=256, method=method)
            img.save(output_path, "PNG", optimize=True, compress_level=9, **extra)

        elif ext == ".webp":
            img.save(output_path, "WEBP", quality=WEBP_QUALITY, method=6, **extra)

        elif ext in (".tif", ".tiff"):
            img.save(output_path, "TIFF", compression="tiff_adobe_deflate", **extra)

        elif ext == ".bmp":
            # BMP has no real compression, so it is saved as a lossless PNG instead
            img.save(output_path, "PNG", optimize=True, compress_level=9)

        elif ext == ".gif":
            frames = [frame.copy() for frame in ImageSequence.Iterator(img)]
            frames[0].save(output_path, "GIF", save_all=len(frames) > 1,
                           append_images=frames[1:], optimize=True,
                           loop=img.info.get("loop", 0),
                           duration=img.info.get("duration", 100))

        elif ext in (".heic", ".heif"):
            img.save(output_path, "HEIF", quality=HEIC_QUALITY, **extra)


def main():
    print(f"{BLUE}=== Image Compressor ==={RESET_COLOR}\n")
    print(f"Scanning directory: {current_directory}\n")
    if not HEIF_SUPPORTED:
        print(f"{YELLOW}(HEIC support disabled - install pillow-heif to enable it){RESET_COLOR}\n")

    files_to_compress = [
        f for f in os.listdir(current_directory)
        if f.lower().endswith(SUPPORTED_FORMATS)
        and not os.path.splitext(f)[0].endswith(SUFFIX)
    ]

    if not files_to_compress:
        print(f"{YELLOW}No images found to compress.{RESET_COLOR}")
        input("\nPress Enter to exit...")
        return

    total_before = 0
    total_after = 0
    fail_count = 0
    skip_count = 0

    for idx, file_name in enumerate(files_to_compress, 1):
        input_path = os.path.join(current_directory, file_name)
        base_name, ext = os.path.splitext(file_name)
        ext = ext.lower()
        if ext == ".bmp":
            # Avoid clashing with a PNG that has the same base name
            output_file_name = f"{base_name}_bmp{SUFFIX}.png"
        else:
            output_file_name = f"{base_name}{SUFFIX}{ext}"
        output_path = os.path.join(current_directory, output_file_name)

        truncated_file = (file_name[:25] + '..') if len(file_name) > 25 else file_name
        print(f"{GREEN}[{idx}/{len(files_to_compress)}] Compressing: {truncated_file}{RESET_COLOR}", end=" ")

        try:
            compress_image(input_path, output_path, ext)
            before = os.path.getsize(input_path)
            after = os.path.getsize(output_path)
            if after >= before:
                # Compression didn't help - don't keep a bigger copy
                os.remove(output_path)
                skip_count += 1
                print(f"{BLUE}Skipped (already optimized, {format_size(before)}){RESET_COLOR}")
                continue
            total_before += before
            total_after += after
            saved = (1 - after / before) * 100
            print(f"{YELLOW}{format_size(before)} -> {format_size(after)} ({saved:.1f}% smaller){RESET_COLOR}")
        except Exception as e:
            fail_count += 1
            if os.path.exists(output_path):
                os.remove(output_path)
            print(f"{RED}Failed ({e}){RESET_COLOR}")

    print(f"\n{YELLOW}=== Summary ==={RESET_COLOR}")
    print(f"Compressed: {GREEN}{len(files_to_compress) - fail_count - skip_count}{RESET_COLOR} files")
    if skip_count:
        print(f"Skipped (already optimized): {BLUE}{skip_count}{RESET_COLOR} files")
    if fail_count:
        print(f"Failed: {RED}{fail_count}{RESET_COLOR} files")
    if total_before > 0:
        saved_total = (1 - total_after / total_before) * 100
        print(f"Total: {format_size(total_before)} -> {format_size(total_after)} "
              f"({GREEN}{saved_total:.1f}% smaller{RESET_COLOR})")

    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
