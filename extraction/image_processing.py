
import cv2

def preprocess_image(image_path):
    """
    Improve receipt image quality before OCR.
    """
    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unable to read the image file.")

    # Convert image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Remove noise
    denoised = cv2.GaussianBlur(gray, (3, 3), 0)

    # Convert into black and white
    processed = cv2.threshold(
        denoised,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    return processed
