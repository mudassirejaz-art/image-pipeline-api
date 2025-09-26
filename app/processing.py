from pathlib import Path
from PIL import Image as PILImage, ImageDraw, ImageFont
import asyncio

STORAGE_ROOT = Path("storage")
RESIZED = STORAGE_ROOT / "resized"
THUMBNAILS = STORAGE_ROOT / "thumbnails"
WATERMARKED = STORAGE_ROOT / "watermarked"

RESIZED.mkdir(parents=True, exist_ok=True)
THUMBNAILS.mkdir(parents=True, exist_ok=True)
WATERMARKED.mkdir(parents=True, exist_ok=True)

async def process_image(img):
    """
    Resize, create thumbnail, add watermark.
    img.stored_original = path of uploaded image
    """
    path = Path(img.stored_original)
    original = PILImage.open(path)

    # --- Resize ---
    resized = original.copy()
    resized.thumbnail((800, 800))
    resized_path = RESIZED / path.name
    resized.save(resized_path)

    # --- Thumbnail ---
    thumb = original.copy()
    thumb.thumbnail((150, 150))
    thumb_path = THUMBNAILS / f"{path.stem}_thumb{path.suffix}"
    thumb.save(thumb_path)

    # --- Watermark ---
    watermarked = original.copy()
    draw = ImageDraw.Draw(watermarked)
    font = ImageFont.load_default()
    draw.text((10, 10), "WATERMARK", font=font, fill=(255,0,0))
    wm_path = WATERMARKED / path.name
    watermarked.save(wm_path)

    # simulate long processing
    await asyncio.sleep(0.5)
