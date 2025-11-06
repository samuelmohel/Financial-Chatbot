from __future__ import annotations
from typing import Dict, Any, Optional, List
from phi.agent import Agent  # still fine
import requests
from src.config import WORLD_BANK_API_BASE, TRADING_ECON_API_KEY


def _wb_get(indicator: str, country: str = "WLD", date: Optional[str] = None, per_page: int = 1000) -> List[Dict[str, Any]]:
    params = {"format": "json", "per_page": per_page}
    if date:
        params["date"] = date
    url = f"{WORLD_BANK_API_BASE}/country/{country}/indicator/{indicator}"
    r = requests.get(url, params=params, timeout=20)
    r.raise_for_status()
    data = r.json()
    if not isinstance(data, list) or len(data) < 2:
        return []
    return data[1] or []


def get_gdp(country_code: str = "WLD", date: Optional[str] = None) -> Dict[str, Any]:
    """Retrieve GDP data from the World Bank API."""
    try:
        rows = _wb_get("NY.GDP.MKTP.CD", country_code, date=date)
        out = [
            {"country": r["country"]["value"], "date": r["date"], "value": r["value"]}
            for r in rows if r.get("value") is not None
        ]
        return {"indicator": "GDP (current US$)", "source": "World Bank", "data": out}
    except Exception as e:
        return {"error": str(e)}


def get_inflation(country_code: str = "WLD", date: Optional[str] = None) -> Dict[str, Any]:
    """Retrieve inflation data from the World Bank API."""
    try:
        rows = _wb_get("FP.CPI.TOTL.ZG", country_code, date=date)
        out = [
            {"country": r["country"]["value"], "date": r["date"], "value": r["value"]}
            for r in rows if r.get("value") is not None
        ]
        return {"indicator": "Inflation, consumer prices (annual %)", "source": "World Bank", "data": out}
    except Exception as e:
        return {"error": str(e)}


def get_interest_rate(country: str = "united states") -> Dict[str, Any]:
    """Retrieve interest rate data from TradingEconomics API."""
    try:
        if not TRADING_ECON_API_KEY:
            return {"warning": "TRADING_ECON_API_KEY not set", "tip": "Set it in .env for richer data."}

        url = "https://api.tradingeconomics.com/interestRate"
        r = requests.get(url, params={"c": country, "format": "json", "client": TRADING_ECON_API_KEY}, timeout=20)
        r.raise_for_status()
        data = r.json()
        items = [{
            "country": d.get("Country"),
            "last": d.get("LatestValue"),
            "unit": d.get("Unit"),
            "last_update": d.get("LatestValueDate"),
            "source": "TradingEconomics",
        } for d in (data if isinstance(data, list) else [data])]
        return {"data": items}
    except Exception as e:
        return {"error": str(e)}
