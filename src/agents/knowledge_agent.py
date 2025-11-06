from __future__ import annotations
from phi.assistant import Assistant
from src.tools.financial_data_tool import get_gdp, get_inflation, get_interest_rate
from src.chains.financial_chain import macro_answer

class KnowledgeAgent:
    def __init__(self) -> None:
        self.assistant = Assistant(name="KnowledgeAgent", tools=[get_gdp, get_inflation, get_interest_rate], show_tool_calls=True)

    def run(self, query: str) -> str:
        q = query.lower()
        if "gdp" in q:
            cc = "WLD"
            for tok in q.replace(",", " ").split():
                if len(tok) in (2,3) and tok.isalpha():
                    cc = tok.upper()
            data = get_gdp(country_code=cc)
            return macro_answer(query, data)
        if "inflation" in q:
            cc = "WLD"
            for tok in q.replace(",", " ").split():
                if len(tok) in (2,3) and tok.isalpha():
                    cc = tok.upper()
            data = get_inflation(country_code=cc)
            return macro_answer(query, data)
        if "interest" in q or "policy rate" in q:
            data = get_interest_rate(country=query)
            return macro_answer(query, data)
        return "Please specify a macro topic (GDP, inflation, interest rate) and (optionally) a country code, e.g., 'GDP USA'."
