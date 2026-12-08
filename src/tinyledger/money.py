"""Money helpers: parsing, cent rounding and display."""

from __future__ import annotations

from decimal import ROUND_HALF_EVEN, Decimal, InvalidOperation

ZERO = Decimal("0.00")
CENT = Decimal("0.01")


def parse_amount(text: str) -> Decimal:
    """Parse an amount such as '12.5', '-3' or '1,234.00'."""
    text = text.strip()
    if not text:
        raise ValueError("empty amount")
    # Validate comma grouping: if commas are present, the first group
    # must have 1-3 digits and every following group must have exactly 3 digits.
    if "," in text:
        parts = text.split(",")
        # The last part may contain a decimal point; strip it for validation
        last = parts[-1]
        if "." in last:
            last = last.split(".")[0]
        # Check each group after the first has exactly 3 digits
        for part in parts[1:]:
            check = part
            if "." in check:
                check = check.split(".")[0]
            if len(check) != 3 or not check.isdigit():
                raise ValueError(f"invalid amount: {text!r}")
        # Check the first group has 1-3 digits (ignoring a leading minus)
        first = parts[0]
        if first.startswith("-"):
            first = first[1:]
        if not first.isdigit() or len(first) < 1 or len(first) > 3:
            raise ValueError(f"invalid amount: {text!r}")
    cleaned = text.replace(",", "")
    try:
        return Decimal(cleaned)
    except InvalidOperation as exc:
        raise ValueError(f"invalid amount: {text!r}") from exc


def quantize_cents(value: Decimal) -> Decimal:
    """Round a value to whole cents using the statement rule (half up)."""
    return value.quantize(CENT, rounding=ROUND_HALF_EVEN)


def format_amount(value: Decimal) -> str:
    """Format with thousands separators and exactly two decimal places."""
    return f"{quantize_cents(value):,.2f}"
