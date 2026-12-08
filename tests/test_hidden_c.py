from datetime import date
import pytest

def test_parse_date_requires_calendar_iso_spelling():
    from tinyledger.period import parse_date
    assert parse_date("2026-02-14") == date(2026,2,14)
    with pytest.raises(ValueError):
        parse_date("2026-W07-6")

def test_rejects_compact_and_slash_dates():
    from tinyledger.period import parse_date
    for value in ("20260214", "2026/02/14"):
        with pytest.raises(ValueError):
            parse_date(value)
