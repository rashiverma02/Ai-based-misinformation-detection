import io
import re
from dataclasses import dataclass, field
from typing import Optional

import pytesseract
from PIL import Image, ImageOps, ImageStat

MIN_WORDS_FOR_MODEL = 30
UI_NOISE = re.compile(r"(like|comment|share|reply|read more|see more)", re.IGNORECASE)


class OCRUnavailable(Exception):
    """Raised when OCR (Tesseract) is not installed."""


@dataclass
class OCRResult:
    text: str
    word_count: int
    confidence: Optional[float]
    warnings: list = field(default_factory=list)


def preprocess_image(image):
    """Improve screenshot quality before OCR."""
    image = ImageOps.exif_transpose(image).convert("RGB")

    width, height = image.size
    longest = max(width, height)
    if longest < 1600:
        scale = 1600 / longest
        image = image.resize((int(width * scale), int(height * scale)), Image.LANCZOS)

    gray = ImageOps.grayscale(image)
    if ImageStat.Stat(gray).mean[0] < 110:  # dark-mode screenshot
        gray = ImageOps.invert(gray)
    return ImageOps.autocontrast(gray)


def clean_ocr_text(text):
    """Drop blank lines and social-media button text, then collapse whitespace."""
    kept = [ln.strip() for ln in text.splitlines()
            if ln.strip() and not UI_NOISE.fullmatch(ln.strip())]
    return re.sub(r"\s+", " ", " ".join(kept)).strip()


def _lines_from_data(data):
    """Rebuild real text lines from image_to_data so line-level cleaning works."""
    lines, order = {}, []
    for i, word in enumerate(data["text"]):
        word = word.strip()
        if not word:
            continue
        key = (data["block_num"][i], data["par_num"][i], data["line_num"][i])
        if key not in lines:
            lines[key] = []
            order.append(key)
        lines[key].append(word)
    return "\n".join(" ".join(lines[k]) for k in order)


def extract_text(image, lang="eng"):
    """Extract text from image bytes, a file-like object or a PIL image."""
    try:
        if isinstance(image, (bytes, bytearray)):
            image = Image.open(io.BytesIO(image))
        elif not isinstance(image, Image.Image):
            image = Image.open(image)

        prepared = preprocess_image(image)
        data = pytesseract.image_to_data(prepared, lang=lang, config="--oem 3 --psm 3",
                                         output_type=pytesseract.Output.DICT)

        confidences = []
        for word, conf in zip(data["text"], data["conf"]):
            try:
                if word.strip() and float(conf) >= 0:
                    confidences.append(float(conf))
            except (ValueError, TypeError):
                pass

        text = clean_ocr_text(_lines_from_data(data))
        word_count = len(text.split())
        avg_conf = sum(confidences) / len(confidences) if confidences else None

        warnings = []
        if word_count == 0:
            warnings.append("No text detected. Try a clearer image.")
        elif word_count < MIN_WORDS_FOR_MODEL:
            warnings.append(f"Fewer than {MIN_WORDS_FOR_MODEL} words detected. "
                            "A longer article is recommended for classification.")
        if avg_conf is not None and avg_conf < 60:
            warnings.append("OCR confidence is low. Please review the extracted text.")

        return OCRResult(text=text, word_count=word_count, confidence=avg_conf, warnings=warnings)

    except pytesseract.TesseractNotFoundError as error:
        raise OCRUnavailable(
            "Tesseract OCR is not installed. Install it (on Streamlit Cloud, add "
            "'tesseract-ocr' to packages.txt) or paste the text instead."
        ) from error
    except Exception as error:
        raise RuntimeError(f"OCR extraction failed: {error}") from error
