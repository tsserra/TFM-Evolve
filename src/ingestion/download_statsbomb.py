from pathlib import Path
import subprocess
import tempfile
import shutil

# Define the URL of the GitHub repository containing the StatsBomb data
URL = "https://github.com/hudl/open-data.git"
# Define the root directory and destination path for the downloaded data
ROOT = Path(__file__).resolve().parents[2]
# Define the destination path for the downloaded data
DESTINATION = ROOT / "data" / "bronze" / "statsbomb"



def download_statsbomb():
    print(f"Downloading StatsBomb data from {URL} to {DESTINATION}")

    DESTINATION.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:

        repository = Path(tmp) / "open-data"
        print("Downloading StatsBomb data...")

        # Clone the repository into the temporary directory depth 1 to avoid downloading the entire history
        subprocess.run(["git", "clone","--depth", "1", URL, str(repository)], check=True)

        # Copy the contents of the repository to the destination directory
        shutil.copytree(repository / "data", DESTINATION, dirs_exist_ok=True)

        # Retrieve the source repository commit hash to keep track of the version of the data (Git commit hash)
        commit = subprocess.check_output(
            ["git", "-C", str(repository), "rev-parse", "HEAD"],
            text=True
        ).strip()

        # Save the commit hash to a file in the destination directory
        (DESTINATION / "_source_commit.txt").write_text(commit, encoding="utf-8")

    # Count the number of files downloaded and print the result
    total = sum(1 for _ in DESTINATION.rglob("*.json"))

    # Display download summary
    print("Download completed.")
    print(f"JSON files: {total}")
    print(f"Source commit: {commit}")
    print(f"Destination: {DESTINATION}")

if __name__ == "__main__":
    download_statsbomb()