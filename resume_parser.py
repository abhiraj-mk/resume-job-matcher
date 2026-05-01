import PyPDF2
import pytesseract
from PIL import Image
from pdf2image import convert_from_bytes
import io

# ── SET YOUR PATHS HERE ──────────────────────────────────────────
# After installing Tesseract, paste its install path below:
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# After installing Poppler, paste its bin folder path below:
POPPLER_PATH = r'C:\Users\Abhiraj Sinha\Downloads\Release-25.12.0-0\poppler-25.12.0\Library\bin'
# ────────────────────────────────────────────────────────────────


def extract_text_pypdf(file_bytes: bytes) -> str:
    """Try normal text extraction first (fast)."""
    try:
        reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
        text = ""
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
        return text.strip()
    except Exception:
        return ""


def extract_text_ocr(file_bytes: bytes) -> str:
    """Convert PDF pages to images and run OCR on each page."""
    try:
        images = convert_from_bytes(file_bytes, poppler_path=POPPLER_PATH, dpi=300)
        text = ""
        for img in images:
            text += pytesseract.image_to_string(img) + "\n"
        return text.strip()
    except Exception as e:
        raise RuntimeError(f"OCR failed: {str(e)}")


def extract_text(file) -> str:
    """
    Smart extraction:
    1. Try PyPDF2 first (fast, works for text-based PDFs)
    2. If little/no text found, fallback to OCR (for image/designed PDFs)
    """
    file_bytes = file.read()

    # Step 1: Try normal extraction
    text = extract_text_pypdf(file_bytes)

    # Step 2: If less than 50 chars, it's likely an image-based PDF → use OCR
    if len(text) < 50:
        print("[INFO] Normal extraction failed — switching to OCR...")
        text = extract_text_ocr(file_bytes)

    return text
