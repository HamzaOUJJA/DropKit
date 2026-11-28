import os
import subprocess

# Get the folder containing the script
script_folder = os.path.dirname(os.path.abspath(__file__))

# Loop through all files in the same folder as main.py
for filename in os.listdir(script_folder):
    if filename.endswith(".mp4"):
        input_path = os.path.join(script_folder, filename)
        output_filename = os.path.splitext(filename)[0] + ".vtt"
        output_path = os.path.join(script_folder, output_filename)
        
        # Construct the ffmpeg command
        command = [
            "ffmpeg", 
            "-i", input_path, 
            "-map", "0:2", 
            output_path
        ]
        
        try:
            # Run the command
            subprocess.run(command, check=True)
            print(f"Extracted subtitles to: {output_path}")
        except subprocess.CalledProcessError as e:
            print(f"Error processing file {filename}: {e}")
