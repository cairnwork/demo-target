from decimal import Decimal

def test_parenthesized_amount_is_negative():
    from tinyledger.money import parse_amount
    assert parse_amount("(12.50)") == Decimal("-12.50")
