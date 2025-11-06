from __future__ import annotations
from phi.assistant import Assistant
from src.tools.stock_tool import get_stock_quote, get_stock_history
from src.chains.stock_chain import stock_summary

class MarketAgent:
    def __init__(self) -> None:
        self.assistant = Assistant(name="MarketAgent", tools=[get_stock_quote, get_stock_history], show_tool_calls=True)

    def run(self, query: str) -> str:
        tokens = query.upper().split()
        ticker = None
        for t in tokens:
            if t.isalpha() and 1 < len(t) <= 5:
                ticker = t
                break
        if not ticker:
            return "Please include a stock ticker symbol, e.g., 'TSLA', 'AAPL'."
        quote = get_stock_quote(ticker)
        hist = get_stock_history(ticker, period="5d", interval="1d")
        return stock_summary(ticker, quote, hist)
