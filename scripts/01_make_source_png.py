
from pathlib import Path
from PIL import Image

ORIG_DIR = Path("dataset/original")
SOURCE_DIR = Path("dataset/source_png")

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".tiff"}

def main():
    SOURCE_DIR.mkdir(parents=True, exist_ok=True)

    images = [p for p in ORIG_DIR.iterdir() if p.suffix.lower() in IMAGE_EXTS]
    if not images:
        print("No images found in dataset/original/")
        return

    print(f"Found {len(images)} images. Creating lossless PNGs in {SOURCE_DIR}...")

    for p in images:
        img = Image.open(p).convert("RGB")
        out_path = SOURCE_DIR / (p.stem + ".png")
        img.save(out_path, format="PNG")

    print("Done: source PNGs created.")

if __name__ == "__main__":
    main()
