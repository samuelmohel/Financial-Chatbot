from __future__ import annotations
from phidata import FunctionTool
import requests
from typing import Dict, Any, Optional

BASE = "https://api.exchangerate.host"

@FunctionTool
def convert_currency(amount: float, from_currency: str, to_currency: str, date: Optional[str] = None) -> Dict[str, Any]:
    endpoint = "convert" if date is None else f"{date}"
    url = f"{BASE}/{endpoint}"
    params = {"from": from_currency.upper(), "to": to_currency.upper(), "amount": amount}
    if date is None:
        url = f"{BASE}/convert"
    try:
        r = requests.get(url, params=params, timeout=15)
        r.raise_for_status()
        data = r.json()
        if date is not None:
            rate = data.get("rates", {}).get(to_currency.upper())
            result = (rate or 0) * amount if rate else None
            return {"amount": amount, "from": from_currency, "to": to_currency, "date": date, "result": result, "rate": rate}
        return {
            "amount": amount, "from": from_currency.upper(), "to": to_currency.upper(),
            "result": data.get("result"),
            "rate": (data.get("info") or {}).get("rate"),
            "date": (data.get("date")),
        }
    except Exception as e:
        return {"error": str(e), "amount": amount, "from": from_currency, "to": to_currency, "date": date}
