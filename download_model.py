import os
import zipfile
from pathlib import Path
from huggingface_hub import snapshot_download

# Original model repository
REPO_ID = "dronefreak/rdd2022-yolov8n"

# Local folder
DOWNLOAD_DIR = Path("rdd2022-yolov8n")

# Download complete repository
print("Downloading model files...")

snapshot_download(
    repo_id=REPO_ID,
    local_dir=str(DOWNLOAD_DIR),
    ignore_patterns=[".cache/*"]
)

print("Download completed!")

# Create ZIP file
ZIP_NAME = "rdd2022-yolov8n.zip"

print("Creating ZIP file...")

with zipfile.ZipFile(
    ZIP_NAME, "w", zipfile.ZIP_DEFLATED
) as zipf:

    for file in DOWNLOAD_DIR.rglob("*"):
        if file.is_file():
            zipf.write(
                file,
                file.relative_to(DOWNLOAD_DIR.parent)
            )

print(f"\nSUCCESS! ZIP created: {ZIP_NAME}")
print("Location:", Path(ZIP_NAME).resolve())
