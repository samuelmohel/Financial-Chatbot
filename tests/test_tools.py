from src.tools.currency_tool import convert_currency
from src.tools.bank_statement_tool import analyze_bank_statement
import os

def test_convert_currency_smoke():
    out = convert_currency(10, "USD", "EUR")
    assert isinstance(out, dict)
    assert "result" in out or "error" in out

def test_analyze_bank_statement_sample():
    sample = "data/sample_bank_statement.csv"
    assert os.path.exists(sample)
    res = analyze_bank_statement(sample)
    assert "total_income" in res and "total_expense" in res and "net" in res
