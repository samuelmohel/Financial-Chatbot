from __future__ import annotations
from phi.agent import Assistant
from src.chains.advice_chain import advice_from_statement

class AdvisorAgent:
    def __init__(self) -> None:
        self.assistant = Assistant(name="AdvisorAgent", tools=[], show_tool_calls=False)

    def run(self, query: str, context=None) -> str:
        if context and "analytics" in context:
            return advice_from_statement(context["analytics"])
        stub = {
            "top_categories": {"Housing": 900, "Groceries": 120, "Utilities": 75, "Subscriptions": 25},
            "total_income": 2500, "total_expense": 1200, "net": 1300, "currency": "USD"
        }
        return advice_from_statement(stub)
