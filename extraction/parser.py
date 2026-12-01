
import re


def parse_receipt_text(text, tax_text=""):
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    # 1. Detect merchant name from the first few lines
    merchant_name = "Unknown"

    for line in lines[:6]:
        letters = re.sub(r"[^A-Za-z]", "", line)

        if (
            len(letters) >= 5
            and not re.search(r"\d{2,}", line)
            and not any(word in line.lower() for word in
                        ["street", "road", "date", "time", "tel"])
        ):
            merchant_name = "Unknown"

            for line in lines[:6]:
                cleaned_line = line.strip("*# -_")
                cleaned_line = re.sub(r'^[^A-Za-z]+', '', cleaned_line)

                # Remove common OCR noise at the beginning
                cleaned_line = re.sub(r'^(?:4k|k)\s+', '', cleaned_line, flags=re.IGNORECASE)

                letters = re.sub(r"[^A-Za-z]", "", cleaned_line)

                if (
                    len(letters) >= 5
                    and not re.search(r"\d{2,}", cleaned_line)
                    and not any(word in cleaned_line.lower() for word in
                                ["street", "road", "date", "time", "tel"])
                ):
                    merchant_name = cleaned_line
                    break

    # 2. Extract date
    date_pattern = (
        r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b'
        r'|\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)'
        r'[a-z]*\s+\d{1,2},?\s+\d{4}\b'
    )

    date_match = re.search(date_pattern, text, re.IGNORECASE)
    date = date_match.group() if date_match else None

    # 3. Extract tax and tip
    tax = None
    tip = None

    for line in lines:
        lower_line = line.lower()
        amounts = re.findall(r'\d+\.\d{2}', line)

        if amounts:
            if "tax" in lower_line and "included" not in lower_line:
                tax = float(amounts[-1])

            if "tip" in lower_line or "gratuity" in lower_line:
                tip = float(amounts[-1])

    # Use separate tax OCR only when the main OCR did not find tax
    if tax is None and tax_text:
        tax_match = re.search(r'(\d+\.\d{2})', tax_text)
        if tax_match:
            tax = float(tax_match.group(1))

    # 4. Extract total amount
    total_amount = None

    for i, line in enumerate(lines):
        lower_line = line.lower()

        if "total" in lower_line and "subtotal" not in lower_line:
            search_text = " ".join(lines[i:i + 3])
            amounts = re.findall(r'\d+\.\d{2}', search_text)

            if amounts:
                total_amount = float(amounts[-1])

    # 5. Extract line items
    items = []

    excluded_words = [
        "total", "subtotal", "tax", "tip",
        "date", "time", "cash", "change",
        "auth", "payment", "visa", "thank you"
    ]

    for line in lines:
        lower_line = line.lower()

        if any(word in lower_line for word in excluded_words):
            continue

        amounts = re.findall(r'\d+\.\d{2}', line)

        if amounts:
            price = float(amounts[-1])
            item_name = re.sub(r'\d+\.\d{2}', '', line).strip()

            if item_name and len(item_name) > 1:
                items.append({
                    "item_name": item_name,
                    "price": price
                })

    return {
        "merchant_name": merchant_name,
        "date": date,
        "items": items,
        "total_amount": total_amount,
        "tax": tax,
        "tip": tip
    }
