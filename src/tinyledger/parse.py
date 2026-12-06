"""CSV reader for transactions. Expected header: date,amount,memo."""

from __future__ import annotations

import csv
import io
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from .money import parse_amount
from .period import parse_date

HEADERS = [
    ["date", "amount", "memo"],
    ["date", "amount", "memo", "category"],
]


@dataclass(frozen=True)
class Transaction:
    day: date
    amount: Decimal
    memo: str
    category: str = ""


def parse_csv(text: str) -> list[Transaction]:
    reader = csv.reader(io.StringIO(text))
    header = next(reader, None)
    if header is None:
        return []
    normalised = [column.strip().lower() for column in header]
    if normalised not in HEADERS:
        raise ValueError(f"unexpected header: {header!r}")
    transactions = []
    for lineno, row in enumerate(reader, start=2):
        if not row or all(not cell.strip() for cell in row):
            continue
        expected_fields = len(normalised)
        if len(row) != expected_fields:
            raise ValueError(f"line {lineno}: expected {expected_fields} fields, got {len(row)}")
        day_text, amount_text, memo = row[:3]
        category = row[3].strip() if len(row) == 4 else ""
        transactions.append(
            Transaction(parse_date(day_text), parse_amount(amount_text), memo.strip(), category)
        )
    return transactions
