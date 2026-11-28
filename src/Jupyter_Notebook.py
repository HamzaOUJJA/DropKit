import os
import subprocess
import sys

def main():
    # Path to your project
    project_dir = os.path.expanduser("~/Desktop/github")

    # Virtual environment path
    venv_activate = os.path.join(project_dir, "venv", "bin", "activate")

    # Check if virtualenv exists
    if not os.path.exists(venv_activate):
        print("❌ Virtual environment not found:", venv_activate)
        sys.exit(1)

    # Command to run inside the shell
    command = f"source {venv_activate} && jupyter notebook"

    # Run the command in a new shell
    subprocess.run(command, shell=True, executable="/bin/bash", cwd=project_dir)

if __name__ == "__main__":
    main()
