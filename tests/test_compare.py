from src.utils.compare import compare_analytics

def test_compare_analytics_basic():
    a = {"total_income": 100, "total_expense": 50, "net": 50, "top_categories": {"Housing": 40, "Utilities": 10}}
    b = {"total_income": 120, "total_expense": 55, "net": 65, "top_categories": {"Housing": 35, "Groceries": 15}}
    c = compare_analytics(a, b)
    assert "net" in c and "categories" in c
    assert "Housing" in c["categories"]
