from pathlib import Path
from PIL import Image

# -----------------------------
# Configuration
# -----------------------------
SOURCE_DIR = Path("dataset/original/Sample")
OUT_DIR = Path("dataset/compressed")

CODECS = ["jpeg", "webp"]
QUALITIES = [50, 40, 30, 10, 20]

# -----------------------------
def compress_image(img_path: Path, codec: str, quality: int):
    img = Image.open(img_path).convert("RGB")

    out_dir = OUT_DIR / codec / f"q{quality}"
    out_dir.mkdir(parents=True, exist_ok=True)

    if codec == "jpeg":
        out_path = out_dir / f"{img_path.stem}.jpg"
        img.save(
            out_path,
            format="JPEG",
            quality=quality,
            optimize=True
        )

    elif codec == "webp":
        out_path = out_dir / f"{img_path.stem}.webp"
        img.save(
            out_path,
            format="WEBP",
            quality=quality,
            method=6  # slower but better compression
        )

    else:
        raise ValueError(f"Unsupported codec: {codec}")

# -----------------------------
def main():
    images = list(SOURCE_DIR.glob("*.png"))

    if not images:
        print("No PNG images found in dataset/source_png/")
        print("Run 01_make_source_png.py first.")
        return

    print(f"Compressing {len(images)} images...")

    for img_path in images:
        for codec in CODECS:
            for q in QUALITIES:
                compress_image(img_path, codec, q)

    print("Done.")
    print("Compressed images saved under dataset/compressed/")

# -----------------------------
if __name__ == "__main__":
    main()
