
import pytesseract
from PIL import Image, ImageEnhance, ImageOps

# Tesseract executable path for Windows
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text_from_image(image_path):
    """Extract text from a receipt image using Tesseract OCR."""
    try:
        image = Image.open(image_path).convert("RGB")

        # Enlarge the receipt image
        image = image.resize(
            (image.width * 2, image.height * 2),
            Image.Resampling.LANCZOS
        )

        extracted_text = pytesseract.image_to_string(
            image,
            config="--psm 6"
        )

        return extracted_text.strip()

    except Exception as e:
        print(f"OCR Error: {e}")
        return ""


def extract_tax_text_from_image(image_path):
    """Extract text specifically from the tax section."""
    try:
        image = Image.open(image_path).convert("RGB")

        width, height = image.size

        # Crop the lower portion of the receipt
        tax_region = image.crop((
            int(width * 0.70),
            int(height * 0.55),
            width,
            int(height * 0.78)
        ))

        # Convert to grayscale
        tax_region = ImageOps.grayscale(tax_region)

        # Improve contrast
        tax_region = ImageOps.autocontrast(tax_region)
        tax_region = ImageEnhance.Contrast(tax_region).enhance(2.0)

        # Enlarge the cropped region
        tax_region = tax_region.resize(
            (tax_region.width * 4, tax_region.height * 4),
            Image.Resampling.LANCZOS
        )

        return pytesseract.image_to_string(
            tax_region,
            config="--psm 6"
        ).strip()

    except Exception as e:
        print(f"Tax OCR Error: {e}")
        return ""
