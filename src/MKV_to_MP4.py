import os
import subprocess
import sys

def convert_mkv_to_mp4():
    print("hello")

    # Get the directory where the script or executable is located
    current_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
    print(f"Current directory: {current_dir}")

    # Change the working directory to where the executable is located
    os.chdir(current_dir)

    # Loop through all files in the directory
    for file in os.listdir(current_dir):
        print(f"File being checked: {file}")  # Debugging: display filename
        print(f"Contains '.mkv': {'.mkv' in file}")  # Debugging: check if '.mkv' is in filename
        
        # Check if the file contains ".mkv"
        if ".mkv" in file:
            mp4_file = file.rsplit('.', 1)[0] + ".mp4"
            command = ["ffmpeg", "-i", file, "-codec", "copy", mp4_file]
            print(f"Converting {file} to {mp4_file}...")
            try:
                subprocess.run(command, check=True)
                print(f"Successfully converted: {file}")
            except subprocess.CalledProcessError as e:
                print(f"Error converting {file}: {e}")

if __name__ == "__main__":
    convert_mkv_to_mp4()
