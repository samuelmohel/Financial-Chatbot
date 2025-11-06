from __future__ import annotations
from phi.tools import FunctionTool
import yfinance as yf
from typing import Dict, Any

@FunctionTool
def get_stock_quote(ticker: str) -> Dict[str, Any]:
    try:
        t = yf.Ticker(ticker)
        info = t.fast_info
        last_price = float(info.get("last_price"))
        prev_close = float(info.get("previous_close") or 0.0)
        change = None
        pct = None
        if prev_close:
            change = last_price - prev_close
            pct = (change / prev_close) * 100.0
        return {
            "ticker": ticker.upper(),
            "last_price": last_price,
            "previous_close": prev_close,
            "change": change,
            "percent_change": pct,
            "currency": info.get("currency"),
            "exchange": info.get("exchange"),
        }
    except Exception as e:
        return {"ticker": ticker, "error": str(e)}

@FunctionTool
def get_stock_history(ticker: str, period: str = "1mo", interval: str = "1d") -> Dict[str, Any]:
    try:
        t = yf.Ticker(ticker)
        df = t.history(period=period, interval=interval)
        if df is None or df.empty:
            return {"ticker": ticker.upper(), "error": "No history returned"}
        hist = [
            {
                "date": str(idx.date()),
                "open": float(r["Open"]),
                "high": float(r["High"]),
                "low": float(r["Low"]),
                "close": float(r["Close"]),
                "volume": int(r["Volume"]),
            }
            for idx, r in df.iterrows()
        ]
        return {"ticker": ticker.upper(), "period": period, "interval": interval, "history": hist}
    except Exception as e:
        return {"ticker": ticker, "error": str(e)}
