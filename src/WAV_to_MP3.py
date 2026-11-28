import os
import subprocess
import sys

def convert_wav_to_mp3():
    print("Starting WAV to MP3 conversion")

    # Get the directory where the script or executable is located
    current_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
    print(f"Current directory: {current_dir}")

    # Change the working directory to where the executable is located
    os.chdir(current_dir)

    # Loop through all files in the directory
    for file in os.listdir(current_dir):
        print(f"File being checked: {file}")  # Debugging: display filename
        print(f"Contains '.wav': {'.wav' in file}")  # Debugging: check if '.wav' is in filename
        
        # Check if the file contains ".wav"
        if ".wav" in file:
            mp3_file = file.rsplit('.', 1)[0] + ".mp3"
            command = ["ffmpeg", "-i", file, "-codec:a", "libmp3lame", "-qscale:a", "2", mp3_file]
            print(f"Converting {file} to {mp3_file}...")
            try:
                subprocess.run(command, check=True)
                print(f"Successfully converted: {file}")
            except subprocess.CalledProcessError as e:
                print(f"Error converting {file}: {e}")

if __name__ == "__main__":
    convert_wav_to_mp3()
