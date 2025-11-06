from __future__ import annotations
from phi.agent import Assistant
from src.tools.currency_tool import convert_currency
from src.chains.currency_chain import currency_summary

class CurrencyAgent:
    def __init__(self) -> None:
        self.assistant = Assistant(name="CurrencyAgent", tools=[convert_currency], show_tool_calls=True)

    def run(self, query: str) -> str:
        q = query.lower().replace(",", " ")
        parts = q.split()
        amount = None; from_ccy = None; to_ccy = None; date = None
        for i, tok in enumerate(parts):
            if tok.replace(".", "", 1).isdigit():
                amount = float(tok)
            if tok == "to" and i+1 < len(parts):
                to_ccy = parts[i+1].upper()
            if tok == "convert" and i+2 < len(parts):
                from_ccy = parts[i+2].upper()
            if tok.count("-") == 2 and len(tok) == 10:
                date = tok
        if not (amount and from_ccy and to_ccy):
            return "Usage: Convert <amount> <FROM> to <TO> [YYYY-MM-DD]"
        result = convert_currency(amount, from_ccy, to_ccy, date=date)
        return currency_summary({"amount": amount, "from": from_ccy, "to": to_ccy, "date": date}, result)
