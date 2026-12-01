
from extraction.parser import parse_receipt_text


def test_corner_bistro_receipt():
    text = """
    THE CORNER BISTRO
    Date: Feb 20, 2026
    1x Sparkling Water $ 4.00
    2x Caesar Salad $ 22.00
    2x Grilled Salmon $ 48.00
    1x Espresso $ 3.50
    SUBTOTAL $ 77.50
    TAX $ 6.98
    GRATUITY / TIP $ 15.00
    TOTAL DUE $ 99.48
    """

    result = parse_receipt_text(text)

    assert result["merchant_name"] == "THE CORNER BISTRO"
    assert result["date"] == "Feb 20, 2026"
    assert result["total_amount"] == 99.48
    assert result["tax"] == 6.98
    assert result["tip"] == 15.0
    assert len(result["items"]) == 4


def test_quickmart_tax_fallback():
    text = """
    QUICK-MART FUEL & MORE
    02-25-2026
    REGULAR UNLEADED $ 40.30
    MONSTER ENERGY DRINK $ 3.49
    TOTAL PAID $44.07
    """

    result = parse_receipt_text(text, ", $ (0.28")

    assert result["merchant_name"] == "QUICK-MART FUEL & MORE"
    assert result["total_amount"] == 44.07
    assert result["tax"] == 0.28
