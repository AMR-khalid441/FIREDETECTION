"""Simple configuration settings."""

from pathlib import Path

BASE_DIR = Path(__file__).parent.parent

# Model path - check weights/ first, then root
MODEL_PATH = BASE_DIR / "weights" / "best.pt"
if not MODEL_PATH.exists():
    MODEL_PATH = BASE_DIR / "best.pt"

# Output directories
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_IMAGES_DIR = OUTPUT_DIR / "images"
OUTPUT_VIDEOS_DIR = OUTPUT_DIR / "videos"

# Create output directories
OUTPUT_IMAGES_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_VIDEOS_DIR.mkdir(parents=True, exist_ok=True)
