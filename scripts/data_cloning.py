import os
import subprocess

# PhonePe Pulse Github repository URL
REPO_URL = "[link removed]"
DESTINATION_DIR = "../data/phonepe_pulse_raw"

def clone_repository():
    if not os.path.exists(DESTINATION_DIR):
        print(f"Cloning raw data from {REPO_URL}...")
        subprocess.run(["git", "clone", REPO_URL, DESTINATION_DIR])
        print("Cloning complete!")
    else:
        print("Data directory already exists.")

if __name__ == "__main__":
    clone_repository()