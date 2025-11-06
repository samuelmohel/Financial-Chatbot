from __future__ import annotations
from typing import Dict, Any, List
from phidata import FunctionTool
import pandas as pd
import numpy as np
from src.utils.file_handler import load_table

def _normalize(df: pd.DataFrame) -> pd.DataFrame:
    cols = {c.lower().strip(): c for c in df.columns}
    rename_map = {}
    for want in ["date", "description", "amount", "currency", "category"]:
        for k, v in cols.items():
            if want == k:
                rename_map[v] = want
    df = df.rename(columns=rename_map)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
    if "amount" in df.columns:
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    if "currency" not in df.columns:
        df["currency"] = "USD"
    if "category" not in df.columns:
        def guess_cat(s: str) -> str:
            s = (s or "").lower()
            if any(k in s for k in ["supermarket", "grocery", "groceries"]): return "Groceries"
            if any(k in s for k in ["rent", "landlord"]): return "Housing"
            if any(k in s for k in ["uber", "transport", "bus", "train"]): return "Transport"
            if any(k in s for k in ["netflix", "spotify", "stream", "subscription"]): return "Subscriptions"
            if any(k in s for k in ["electric", "water", "gas", "utility"]): return "Utilities"
            if any(k in s for k in ["restaurant", "coffee", "cafe", "food"]): return "Food & Drink"
            if any(k in s for k in ["pharmacy", "medical", "clinic"]): return "Health"
            if any(k in s for k in ["salary", "payroll", "income"]): return "Income"
            return "Other"
        df["category"] = df["description"].apply(guess_cat)
    return df

@FunctionTool
def analyze_bank_statement(path: str) -> Dict[str, Any]:
    try:
        df = load_table(path)
        df = _normalize(df)

        total_income = float(df.loc[df["amount"] > 0, "amount"].sum())
        total_expense = float(-df.loc[df["amount"] < 0, "amount"].sum())
        net = total_income - total_expense

        exp_df = df[df["amount"] < 0].copy()
        cat_totals = exp_df.groupby("category")["amount"].sum().sort_values().abs()
        top_categories = cat_totals.head(20).to_dict()

        exp_df["abs_amount"] = exp_df["amount"].abs()
        recurring = []
        for desc, g in exp_df.groupby(exp_df["description"].str.lower()):
            if len(g) >= 2:
                amt_std = float(g["abs_amount"].std() or 0.0)
                amt_mean = float(g["abs_amount"].mean())
                if amt_mean > 0 and (amt_std < (0.1 * amt_mean)):
                    recurring.append({"description": desc, "times": int(len(g)), "avg_amount": round(amt_mean, 2)})

        df["month"] = df["date"].dt.to_period("M").astype(str)
        monthly = df.groupby("month")["amount"].sum().to_dict()

        return {
            "currency": str(df["currency"].iloc[0]) if len(df) else "USD",
            "total_income": round(total_income, 2),
            "total_expense": round(total_expense, 2),
            "net": round(net, 2),
            "top_categories": {k: round(v, 2) for k, v in top_categories.items()},
            "recurring": recurring,
            "monthly_net": {k: round(float(v), 2) for k, v in monthly.items()},
            "rows": min(len(df), 100000),
        }
    except Exception as e:
        return {"error": str(e), "path": path}
