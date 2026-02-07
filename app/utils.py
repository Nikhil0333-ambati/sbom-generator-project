import json
import subprocess

def get_installed_packages():
    result = subprocess.run(
        ["pip", "freeze"],
        capture_output=True,
        text=True
    )
    packages = result.stdout.splitlines()
    return packages

def save_json(data, filename):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)
