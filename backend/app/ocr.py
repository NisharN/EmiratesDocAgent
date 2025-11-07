import tempfile
import io

from pdf2image import convert_from_bytes
from PIL import Image, ImageOps
import pytesseract


def _preprocess_image(img: Image.Image) -> Image.Image:
    img = img.convert('L')
    img = ImageOps.autocontrast(img)
    return img


def ocr_from_file(file_bytes: bytes, filename: str):
    pages_text = []
    if filename.lower().endswith('.pdf'):
        images = convert_from_bytes(file_bytes, dpi=300)
    else:
        img = Image.open(io.BytesIO(file_bytes))
        images = [img]

    for i, img in enumerate(images):
        img = _preprocess_image(img)
        try:
            osd = pytesseract.image_to_osd(img)
        except Exception:
            osd = None
        text = pytesseract.image_to_string(img)
        conf = 0.95
        pages_text.append({"page": i + 1, "text": text, "ocr_osd": osd, "confidence": conf})
    return pages_text

