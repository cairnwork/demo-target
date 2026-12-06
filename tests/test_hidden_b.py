from datetime import date
from decimal import Decimal

def test_category_flows_from_csv_into_report():
    from tinyledger.parse import parse_csv
    from tinyledger.ledger import Ledger
    from tinyledger.report import render_report
    rows = parse_csv("date,amount,memo,category\n2026-03-04,12.00,Bus fare,Travel\n2026-03-05,8.00,Coffee,Food\n")
    assert len(rows) == 2
    assert rows[0].category == "Travel"
    report = render_report(Ledger(rows), date(2026,3,1), date(2026,3,31))
    assert "Travel" in report and "Food" in report
    assert "Total        20.00" in report

def test_legacy_three_column_csv_has_empty_category():
    from tinyledger.parse import parse_csv
    row = parse_csv("date,amount,memo\n2026-03-04,12.00,Bus fare\n")[0]
    assert row.category == ""
