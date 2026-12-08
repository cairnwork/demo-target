from decimal import Decimal
import pytest

def test_rejects_malformed_thousands_grouping():
    from tinyledger.money import parse_amount
    with pytest.raises(ValueError, match="invalid amount"):
        parse_amount("12,34.50")

def test_accepts_valid_grouped_and_ungrouped_amounts():
    from tinyledger.money import parse_amount
    assert parse_amount("1,234,567.89") == Decimal("1234567.89")
    assert parse_amount("1234.50") == Decimal("1234.50")
