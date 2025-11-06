from __future__ import annotations
from typing import Dict, Any

def compare_analytics(a: Dict[str, Any], b: Dict[str, Any]) -> Dict[str, Any]:
    """Compare two analytics dicts and return deltas and pct changes."""
    def delta_and_pct(old, new):
        d = (new - old)
        pct = (d / old * 100.0) if old else None
        return round(d, 2), (round(pct, 2) if pct is not None else None)

    out = {}
    # Top-level totals
    for k in ["total_income", "total_expense", "net"]:
        d, p = delta_and_pct(a.get(k, 0.0), b.get(k, 0.0))
        out[k] = {"a": a.get(k, 0.0), "b": b.get(k, 0.0), "delta": d, "pct": p}

    # Category changes (expenses)
    cat_a = a.get("top_categories", {})
    cat_b = b.get("top_categories", {})
    categories = set(cat_a.keys()) | set(cat_b.keys())
    cat_changes = {}
    for c in categories:
        av = abs(float(cat_a.get(c, 0.0)))
        bv = abs(float(cat_b.get(c, 0.0)))
        d, p = delta_and_pct(av, bv)
        cat_changes[c] = {"a": av, "b": bv, "delta": d, "pct": p}
    out["categories"] = cat_changes
    return out
